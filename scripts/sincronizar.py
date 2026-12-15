#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mantiene iguales los scripts que dos plugins comparten.

    python3 scripts/sincronizar.py            copia y dice qué cambió
    python3 scripts/sincronizar.py --check    no copia; falla si difieren

`criterio-portfolio` y `criterio-project` comparten la aritmética. Dos copias que se separan es
exactamente la deuda que este proyecto no acepta, y la forma de no tenerla **no** es un
módulo compartido: un plugin instalado tiene que correr solo, y un `import` a la ruta
del otro plugin funciona en este repositorio y falla en el equipo de quien lo instaló,
que es el peor sitio para enterarse.

Así que se copia, y la copia se verifica. La fuente vive en `criterio-portfolio/scripts/` y
ahí se edita; la copia lleva una cabecera que lo dice, y `--check` falla si alguien la
editó en el sitio equivocado. Lo corre `tests/coherencia.py`, de modo que una copia
separada rompe la misma puerta que todo lo demás.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "plugins" / "criterio-portfolio" / "scripts"

# Qué comparte cada plugin, y por qué. Lo que no está aquí no se comparte: el informe
# de un proyecto no es el del portafolio recortado.
SCRIPTS = {
    "criterio-project": {
        "portafolio.py": "la aritmética; `compute` ya trabaja proyecto a proyecto",
        "texto.py": "leer un .docx es leer un .docx",
        "rastro.py": "el rastro de cada corrida lo escribe el arnés, igual para los tres",
        "terminos.py": "la aceptación de los términos se registra igual en los tres",
        "raiz.py": "buscar y marcar la carpeta raíz es igual en todos los agentes (ADR 0011)",
    },
    # Alba no calcula plan ni presupuesto —en definición no existen—, pero sí lee las
    # fichas de los proyectos que ejecutan su producto, y el contrato de campo
    # `{value, source, source_date, state}` es el mismo. `producto.py` lo importa de
    # esta copia en vez de reescribirlo: dos definiciones del mismo campo que se
    # separan es la deuda que este proyecto no acepta.
    "criterio-product": {
        "portafolio.py": "el contrato de campo, y leer la ficha del proyecto que ejecuta el producto",
        "texto.py": "una entrevista llega en .docx tanto como un acta",
        "rastro.py": "el rastro de cada corrida lo escribe el arnés, igual para los tres",
        "terminos.py": "la aceptación de los términos se registra igual en los tres",
        "raiz.py": "buscar y marcar la carpeta raíz es igual en todos los agentes (ADR 0011)",
    },
}

# La familia CFO toma de la PMO lo que es igual en cualquier función —leer un documento,
# registrar la aceptación de los términos— y comparte entre sus dos plugins su propio motor.
# La fuente de `finanzas.py` y de `finance-intake` es criterio-finance, donde se editan.
for _p in ("criterio-finance", "criterio-budget", "criterio-treasury", "criterio-legal", "criterio-compliance", "criterio-assistant",
           "criterio-sales", "criterio-revenue", "criterio-security", "criterio-vulnerability", "criterio-resilience",
           "criterio-roles", "criterio-talent", "criterio-payroll", "criterio-audit-plan", "criterio-audit-work", "criterio-remediation",
           "criterio-data-governance", "criterio-data-quality",
           "criterio-risk-appetite", "criterio-risk-events",
           "criterio-claims", "criterio-campaigns",
           "criterio-changes", "criterio-assets"):
    SCRIPTS[_p] = {
        "texto.py": "un acta llega en .docx en finanzas tanto como en proyectos",
        "terminos.py": "la aceptación de los términos se registra igual en todos los agentes",
        "rastro.py": "el rastro de cada corrida lo escribe el arnés, igual en todas las familias (ADR 0010)",
        "raiz.py": "buscar y marcar la carpeta raíz es igual en todos los agentes (ADR 0011)",
    }
# Rostrum sirve lo que escriben todos: la página del informe de la PMO, su historia y la página de
# cada corrida son de quien las escribe, y el servidor las toma de su copia (ADR 0010).
SCRIPTS["criterio-server"] = {
    "informe.py": "la paleta y la página del informe: el servidor las sirve, no las reescribe",
    "portafolio.py": "la historia de las corridas se lee igual que la escribe la PMO",
    "rastro.py": "la página de una corrida es la que escribe el arnés",
    "terminos.py": "la aceptación de los términos se registra igual en todos los agentes",
    "raiz.py": "el mapa dice si la raíz de cada agente está marcada",
}
# Compartir hallazgos (decisión 0025): el mismo script y el mismo comando en cada agente, con la
# lista de familias que usa la plantilla de hallazgo. El servidor no es un agente: no lo lleva.
AGENTES_COMPARTIR = tuple(p for p in SCRIPTS if p != "criterio-server")
for _p in AGENTES_COMPARTIR:
    SCRIPTS[_p]["compartir.py"] = "compartir hallazgos se arma igual en todos los agentes, desde su rastro (decisión 0025)"
COMANDO_COMPARTIR = RAIZ / "plugins" / "criterio-portfolio" / "commands" / "share-findings.md"
# El arnés de cada agente: el mismo `hooks.json` que llama a su copia de `rastro.py`.
HOOKS = ("criterio-finance", "criterio-budget", "criterio-treasury", "criterio-legal", "criterio-compliance", "criterio-assistant",
         "criterio-sales", "criterio-revenue", "criterio-security", "criterio-vulnerability", "criterio-resilience",
           "criterio-roles", "criterio-talent", "criterio-payroll", "criterio-audit-plan", "criterio-audit-work", "criterio-remediation",
           "criterio-data-governance", "criterio-data-quality",
           "criterio-risk-appetite", "criterio-risk-events",
           "criterio-claims", "criterio-campaigns",
           "criterio-changes", "criterio-assets")
FUENTE_CFO = RAIZ / "plugins" / "criterio-finance" / "scripts"
SCRIPTS_CFO = {
    "criterio-budget": {
        "finanzas.py": "el motor de los dos: Tomás toma la ejecución de la misma contabilidad que cierra Clara",
        "nucleo.py": "tablas, fechas, inventario, señales y reporte: igual en cualquier función",
        "paises.json": "el registro único de países: ningún motor escribe el nombre de un país",
    },
    "criterio-treasury": {
        "finanzas.py": "el motor de los tres: Áurea toma los extractos que concilia Clara y el balance que ella cierra",
        "nucleo.py": "tablas, fechas, inventario, señales y reporte: igual en cualquier función",
        "paises.json": "el registro único de países: ningún motor escribe el nombre de un país",
    },
}
for _p in ("criterio-legal", "criterio-compliance", "criterio-assistant", "criterio-sales", "criterio-revenue",
           "criterio-security", "criterio-vulnerability", "criterio-resilience", "criterio-roles", "criterio-talent", "criterio-payroll",
           "criterio-audit-plan", "criterio-audit-work", "criterio-remediation", "criterio-data-governance", "criterio-data-quality",
           "criterio-risk-appetite", "criterio-risk-events",
           "criterio-claims", "criterio-campaigns",
           "criterio-changes", "criterio-assets"):
    SCRIPTS_CFO[_p] = {"nucleo.py": "tablas, fechas, inventario, señales y reporte: igual en cualquier función",
                       "paises.json": "el registro único de países: ningún motor escribe el nombre de un país"}
# Las reglas de compromiso viven en el núcleo común (ADR 0012): `portafolio.py` lo importa, así que
# va con él a cada plugin que lo trae.
for _p in ("criterio-portfolio", "criterio-project", "criterio-product", "criterio-server"):
    SCRIPTS_CFO[_p] = {"nucleo.py": "las reglas de compromiso, comunes a Samuel, Vera y Ofelia (ADR 0012)",
                       "paises.json": "el registro único de países, que el núcleo carga al importarse"}
# La familia CLO tiene su propio motor, con fuente en criterio-legal.
FUENTE_CLO = RAIZ / "plugins" / "criterio-legal" / "scripts"
SCRIPTS_CLO = {
    "criterio-compliance": {
        "legal.py": "el motor de los dos: Constanza toma de las fichas de Fidel las obligaciones de los contratos",
    },
}
# La familia CCO tiene su propio motor, con fuente en criterio-sales: Valeria toma de las mismas
# exportaciones del CRM lo ganado que Augusto procesa en el embudo.
FUENTE_CCO = RAIZ / "plugins" / "criterio-sales" / "scripts"
SCRIPTS_CCO = {
    "criterio-revenue": {
        "ventas.py": "el motor de los dos: Valeria toma lo ganado de las mismas exportaciones que procesa Augusto",
    },
}
SKILLS_CCO = {
    "criterio-revenue": {
        "sales-intake": "los mismos documentos y la misma estructura",
        "crm-exports": "las mismas exportaciones del CRM, leídas igual",
    },
}
# La familia CISO tiene su propio motor, con fuente en criterio-security: Guillermo y Amparo procesan
# la misma carpeta de seguridad, con la misma referencia, y excluyen lo mismo.
FUENTE_CISO = RAIZ / "plugins" / "criterio-security" / "scripts"
SCRIPTS_CISO = {
    p: {"seguridad.py": "el motor de los tres: la misma carpeta, la misma referencia y lo mismo excluido"}
    for p in ("criterio-vulnerability", "criterio-resilience")
}
SKILLS_CISO = {
    p: {"security-intake": "los mismos documentos y la misma estructura"}
    for p in ("criterio-vulnerability", "criterio-resilience")
}
# La familia CHRO tiene su propio motor, con fuente en criterio-roles: Cándido toma de las fichas de
# Norma los perfiles contra los que contrasta a cada candidato, y la misma lista de lo que no se trata.
FUENTE_CHRO = RAIZ / "plugins" / "criterio-roles" / "scripts"
SCRIPTS_CHRO = {
    "criterio-talent": {
        "talento.py": "el motor de los dos: Cándido contrasta cada candidato con los perfiles que procesó Norma",
        "datos_sensibles.json": "lo que no se pide ni se trata, igual para los perfiles y para los candidatos",
    },
}
SCRIPTS_CHRO["criterio-payroll"] = {
    "talento.py": "el motor de los tres: Mercedes procesa la nómina de la misma carpeta de talento",
    "datos_sensibles.json": "lo que no se pide ni se trata, igual para los perfiles, los candidatos y la nómina",
    "nomina.json": "las reglas de la nómina de cada país, con su norma, su fuente y su estado",
}
SKILLS_CHRO = {
    "criterio-talent": {"talent-intake": "los mismos documentos y la misma estructura"},
}
# La familia CAE tiene su propio motor, con fuente en criterio-audit-plan: Justo y Remedios procesan la
# misma carpeta de auditoría, con la misma metodología.
FUENTE_CAE = RAIZ / "plugins" / "criterio-audit-plan" / "scripts"
SCRIPTS_CAE = {
    p: {"auditoria.py": "el motor de los tres: la misma carpeta, la misma metodología y la misma escala"}
    for p in ("criterio-audit-work", "criterio-remediation")
}
SKILLS_CAE = {
    p: {"audit-intake": "los mismos documentos y la misma estructura",
        "audit-methodology": "la misma metodología en la configuración de los tres"}
    for p in ("criterio-audit-work", "criterio-remediation")
}
# La familia CDO tiene su propio motor, con fuente en criterio-data-governance: Ariadna procesa la misma
# carpeta de datos, con la misma política.
FUENTE_CDO = RAIZ / "plugins" / "criterio-data-governance" / "scripts"
SCRIPTS_CDO = {"criterio-data-quality": {"datos.py": "el motor de las dos: la misma carpeta y la misma política de datos"}}
SKILLS_CDO = {"criterio-data-quality": {"data-intake": "los mismos documentos y la misma estructura",
                                         "data-policy": "la misma política de datos en la configuración de las dos"}}
# La familia CRO tiene su propio motor, con fuente en criterio-risk-appetite: Casandra procesa la misma
# carpeta de riesgos, con el mismo marco de apetito.
FUENTE_CRO = RAIZ / "plugins" / "criterio-risk-appetite" / "scripts"
SCRIPTS_CRO = {"criterio-risk-events": {"riesgos.py": "el motor de los dos: la misma carpeta y el mismo marco de apetito"}}
SKILLS_CRO = {"criterio-risk-events": {"risk-intake": "los mismos documentos y la misma estructura",
                                       "risk-policy": "los mismos plazos del marco en la configuración de los dos"}}
# La familia CMO tiene su propio motor, con fuente en criterio-claims: Próspero procesa la misma carpeta de
# mercadeo, con la misma política de publicidad.
FUENTE_CMO = RAIZ / "plugins" / "criterio-claims" / "scripts"
SCRIPTS_CMO = {"criterio-campaigns": {"mercadeo.py": "el motor de los dos: la misma carpeta y la misma política de publicidad"}}
SKILLS_CMO = {"criterio-campaigns": {"marketing-intake": "los mismos documentos y la misma estructura",
                                     "marketing-policy": "las mismas tolerancias de la política en la configuración de los dos"}}
# La familia CTO tiene su propio motor, con fuente en criterio-changes: Domingo procesa la misma carpeta de
# tecnología, con la misma política.
FUENTE_CTO = RAIZ / "plugins" / "criterio-changes" / "scripts"
SCRIPTS_CTO = {"criterio-assets": {"tecnologia.py": "el motor de los dos: la misma carpeta y la misma política de tecnología"}}
SKILLS_CTO = {"criterio-assets": {"technology-intake": "los mismos documentos y la misma estructura",
                                  "technology-policy": "los mismos plazos y umbrales de la política en la configuración de los dos"}}
SKILLS_CLO = {
    "criterio-compliance": {
        "legal-intake": "los mismos documentos y la misma estructura",
    },
}

SKILLS_CFO = {
    "criterio-budget": {
        "finance-intake": "los mismos documentos, la misma estructura y las mismas columnas",
    },
    "criterio-treasury": {
        "finance-intake": "los mismos documentos, la misma estructura y las mismas columnas",
    },
}

# Lo que viaja con cada plugin instalado, byte a byte: los términos que rigen y el registro
# de versiones. Sin cabecera, porque su huella SHA-256 es la que se publica y la que firma
# cada comprobante; una copia que difiera en un byte tendría otra. La fuente es la raíz.
RAIZ_A_PLUGINS = {
    "TERMS.md": ("TERMS.md", "los términos que rigen, en inglés"),
    "TERMS.es.md": ("TERMS.es.md", "los términos que rigen, en español"),
    "registro/versiones.json": ("REGISTRO.json", "el registro de versiones de la familia"),
}
PLUGINS_FAMILIA = ("criterio-portfolio", "criterio-project", "criterio-product", "criterio-finance", "criterio-budget",
                   "criterio-treasury", "criterio-legal", "criterio-compliance", "criterio-assistant", "criterio-server",
                   "criterio-sales", "criterio-revenue", "criterio-security", "criterio-vulnerability", "criterio-resilience",
           "criterio-roles", "criterio-talent", "criterio-payroll", "criterio-audit-plan", "criterio-audit-work", "criterio-remediation",
           "criterio-data-governance", "criterio-data-quality",
           "criterio-risk-appetite", "criterio-risk-events",
           "criterio-claims", "criterio-campaigns",
           "criterio-changes", "criterio-assets")

# Los skills que son método y no rol. Un riesgo es un riesgo lo mire quien lo mire, y
# la ficha es el contrato de datos de la familia entera. Los que quedan fuera lo hacen
# por alcance, no por casualidad: `portfolio-health` y `portfolio-history` solo tienen
# sentido mirando el conjunto, y un gerente de proyecto no mira el conjunto.
SKILLS = {
    "criterio-project": {
        "project-record": "la ficha: el contrato de datos de toda la familia",
        "document-intake": "qué documento hay que releer y cuál no",
        "commitment-tracking": "la función central de Samuel",
        "raid-taxonomy": "un riesgo es un riesgo lo mire quien lo mire",
        "baseline-variance": "la desviación se calcula igual en un proyecto que en cuarenta",
        "governance-artifacts": "acta, comité, control de cambios y cierre",
        "vendor-control": "contrato contra recibo contra facturación",
        "project-diagnosis": "el diagnóstico desde cero de un proyecto",
    },
    # Lo que Alba comparte es la costura con el resto de la familia: la ficha que nace
    # con el acta, el acta misma, qué documento hay que releer, y la taxonomía a la que
    # se muda un supuesto el día que nadie lo verifica.
    # Ofelia lleva los compromisos de dirección con las mismas reglas que Samuel (ADR 0012).
    "criterio-assistant": {
        "commitment-tracking": "el compromiso vencido, el que nadie fechó y el que se movió: las reglas de Samuel",
    },
    "criterio-product": {
        "project-record": "la ficha nace con el acta, y Alba es quien la crea",
        "document-intake": "una entrevista es un documento, y también envejece",
        "governance-artifacts": "el acta de constitución es la costura con el agente de proyecto",
        "raid-taxonomy": "un supuesto que nadie verifica se vuelve un riesgo, y ahí se registra",
    },
}

CABECERA = """# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/{origen}/scripts/{nombre}. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
"""


# En markdown la marca va como comentario HTML: no se ve al leer el skill, se ve al
# abrirlo para editarlo, que es exactamente cuando hace falta.
MARCA_MD = ("<!-- COPIA · la fuente es plugins/{origen}/skills/{nombre}/. "
            "La escribe scripts/sincronizar.py y no se edita aquí. -->\n")


def con_cabecera(texto: str, nombre: str, origen: str = "criterio-portfolio") -> str:
    """La cabecera va después del shebang, si lo hay, para no romper el ejecutable."""
    marca = CABECERA.format(nombre=nombre, origen=origen)
    if texto.startswith("#!"):
        primera, _, resto = texto.partition("\n")
        return f"{primera}\n{marca}{resto}"
    return marca + texto


def con_marca_md(texto: str, nombre: str, origen: str = "criterio-portfolio") -> str:
    """Después del frontmatter, que tiene que seguir siendo lo primero del archivo."""
    marca = MARCA_MD.format(nombre=nombre, origen=origen)
    if texto.startswith("---\n"):
        fin = texto.find("\n---\n", 4)
        if fin != -1:
            corte = fin + len("\n---\n")
            return texto[:corte] + marca + texto[corte:]
    return marca + texto


def _comparar(copia: Path, esperado: str, etiqueta: str, porque: str,
              escribir: bool, modo: int, estado: dict) -> None:
    actual = copia.read_text(encoding="utf-8") if copia.exists() else None
    if actual == esperado:
        estado["iguales"] += 1
        print(f"  igual   {etiqueta}   · {porque}")
        return
    if not escribir:
        falta = "no existe" if actual is None else "difiere de la fuente"
        estado["problemas"].append(f"{etiqueta} {falta}")
        return
    copia.parent.mkdir(parents=True, exist_ok=True)
    copia.write_text(esperado, encoding="utf-8")
    copia.chmod(modo)
    estado["tocados"].append(etiqueta)
    print(f"  copiado {etiqueta}   · {porque}")


# Las plantillas de issue llevan la lista de familias con sus agentes. Sale de cada familia.json,
# para que una familia nueva no se quede fuera del canal por el que se comparte un hallazgo.
PLANTILLAS = RAIZ / ".github" / "ISSUE_TEMPLATE"
ORDEN_FAMILIAS = ["pmo", "cfo", "clo", "ea", "cco", "ciso", "chro"]


def opciones_familias() -> list[str]:
    familias = [json.loads(f.read_text(encoding="utf-8"))
                for f in sorted((RAIZ / "families").glob("*/familia.json"))]
    familias.sort(key=lambda d: (ORDEN_FAMILIAS.index(d["sigla"]) if d["sigla"] in ORDEN_FAMILIAS
                                 else len(ORDEN_FAMILIAS), d["sigla"]))
    return [f"Criterio {d['sigla'].upper()} · " + ", ".join(a["nombre"] for a in d["agentes"])
            for d in familias] + ["Rostrum"]


def plantilla_con_familias(texto: str) -> str:
    patron = re.compile(r"(    id: familia\n    attributes:\n      label: [^\n]*\n      options:\n)"
                        r"((?:        - [^\n]*\n)+)")
    lineas = "".join(f"        - {o}\n" for o in opciones_familias())
    return patron.sub(lambda m: m.group(1) + lineas, texto, count=1)


def _con_traducciones(tabla: dict, fuente_dir: Path) -> None:
    """Cada motor viaja con la traducción de sus textos: `<motor>.en.json` va adonde va `<motor>.py`.
    El de nucleo sale de criterio-finance, que es su fuente, aunque la tabla lo copie de otro plugin."""
    for archivos in tabla.values():
        for nombre in list(archivos):
            if not nombre.endswith(".py"):
                continue
            en = nombre[:-3] + ".en.json"
            if (fuente_dir / en).exists() or (nombre == "nucleo.py" and (FUENTE_CFO / en).exists()):
                archivos.setdefault(en, f"la traducción de los textos de {nombre}: viaja con el motor")


def revisar(escribir: bool) -> int:
    estado = {"problemas": [], "tocados": [], "iguales": 0}
    _con_traducciones(SCRIPTS, FUENTE)
    for _d, _t in ((FUENTE_CFO, SCRIPTS_CFO), (FUENTE_CLO, SCRIPTS_CLO), (FUENTE_CCO, SCRIPTS_CCO), (FUENTE_CISO, SCRIPTS_CISO),
                   (FUENTE_CHRO, SCRIPTS_CHRO), (FUENTE_CAE, SCRIPTS_CAE), (FUENTE_CDO, SCRIPTS_CDO), (FUENTE_CRO, SCRIPTS_CRO),
                   (FUENTE_CMO, SCRIPTS_CMO), (FUENTE_CTO, SCRIPTS_CTO)):
        _con_traducciones(_t, _d)

    for plugin, archivos in sorted(SCRIPTS.items()):
        for nombre, porque in sorted(archivos.items()):
            origen = FUENTE / nombre
            if not origen.exists():
                estado["problemas"].append(f"falta la fuente {origen.relative_to(RAIZ)}")
                continue
            texto = origen.read_text(encoding="utf-8")
            _comparar(RAIZ / "plugins" / plugin / "scripts" / nombre,
                      texto if origen.suffix == ".json" else con_cabecera(texto, nombre),
                      f"{plugin}/scripts/{nombre}", porque, escribir,
                      origen.stat().st_mode, estado)

    for fuente_dir, origen_plugin, tabla in ((FUENTE_CFO, "criterio-finance", SCRIPTS_CFO),
                                             (FUENTE_CLO, "criterio-legal", SCRIPTS_CLO),
                                             (FUENTE_CCO, "criterio-sales", SCRIPTS_CCO),
                                             (FUENTE_CISO, "criterio-security", SCRIPTS_CISO),
                                             (FUENTE_CHRO, "criterio-roles", SCRIPTS_CHRO),
                                             (FUENTE_CAE, "criterio-audit-plan", SCRIPTS_CAE),
                                             (FUENTE_CDO, "criterio-data-governance", SCRIPTS_CDO),
                                             (FUENTE_CRO, "criterio-risk-appetite", SCRIPTS_CRO),
                                             (FUENTE_CMO, "criterio-claims", SCRIPTS_CMO),
                                             (FUENTE_CTO, "criterio-changes", SCRIPTS_CTO)):
        for plugin, archivos in sorted(tabla.items()):
            for nombre, porque in sorted(archivos.items()):
                origen = fuente_dir / nombre
                if not origen.exists():
                    estado["problemas"].append(f"falta la fuente {origen.relative_to(RAIZ)}")
                    continue
                texto = origen.read_text(encoding="utf-8")
                # Un JSON no admite comentarios: se copia tal cual, y su campo «nota» dice cuál es la fuente.
                _comparar(RAIZ / "plugins" / plugin / "scripts" / nombre,
                          texto if origen.suffix == ".json" else con_cabecera(texto, nombre, origen_plugin),
                          f"{plugin}/scripts/{nombre}", porque, escribir,
                          origen.stat().st_mode, estado)

    for fuente_dir, origen_plugin, tabla in ((FUENTE.parent, "criterio-portfolio", SKILLS),
                                             (FUENTE_CFO.parent, "criterio-finance", SKILLS_CFO),
                                             (FUENTE_CLO.parent, "criterio-legal", SKILLS_CLO),
                                             (FUENTE_CCO.parent, "criterio-sales", SKILLS_CCO),
                                             (FUENTE_CISO.parent, "criterio-security", SKILLS_CISO),
                                             (FUENTE_CHRO.parent, "criterio-roles", SKILLS_CHRO),
                                             (FUENTE_CAE.parent, "criterio-audit-plan", SKILLS_CAE),
                                             (FUENTE_CDO.parent, "criterio-data-governance", SKILLS_CDO),
                                             (FUENTE_CRO.parent, "criterio-risk-appetite", SKILLS_CRO),
                                             (FUENTE_CMO.parent, "criterio-claims", SKILLS_CMO),
                                             (FUENTE_CTO.parent, "criterio-changes", SKILLS_CTO)):
        for plugin, skills in sorted(tabla.items()):
            for nombre, porque in sorted(skills.items()):
                carpeta = fuente_dir / "skills" / nombre
                if not carpeta.is_dir():
                    estado["problemas"].append(f"falta el skill fuente {nombre}")
                    continue
                # Un skill es una carpeta: SKILL.md y lo que cuelgue de él. Se copia entero,
                # porque media copia es peor que ninguna.
                for origen in sorted(x for x in carpeta.rglob("*") if x.is_file()):
                    rel = origen.relative_to(carpeta)
                    texto = origen.read_text(encoding="utf-8")
                    if origen.name == "SKILL.md":
                        texto = con_marca_md(texto, nombre, origen_plugin)
                    _comparar(RAIZ / "plugins" / plugin / "skills" / nombre / rel, texto,
                              f"{plugin}/skills/{nombre}/{rel}", porque, escribir,
                              origen.stat().st_mode, estado)

    hooks = FUENTE.parent / "hooks" / "hooks.json"
    # Un plugin con el hook y sin su área en el rastro dispara el hook y no deja corrida (CISO-2).
    texto_rastro = (FUENTE / "rastro.py").read_text(encoding="utf-8")
    for plugin in HOOKS:
        if f'"{plugin}":' not in texto_rastro.split("NOMBRE = ", 1)[0]:
            estado["problemas"].append(f"{plugin} lleva el hook del rastro y rastro.py no sabe cuál es su área (AGENTE)")
    for plugin in HOOKS:
        _comparar(RAIZ / "plugins" / plugin / "hooks" / "hooks.json", hooks.read_text(encoding="utf-8"),
                  f"{plugin}/hooks/hooks.json", "el arnés llama a su copia de rastro.py, como en la familia PMO",
                  escribir, 0o644, estado)

    for plugin in PLUGINS_FAMILIA:
        for fuente, (destino, porque) in sorted(RAIZ_A_PLUGINS.items()):
            origen = RAIZ / fuente
            if not origen.exists():
                estado["problemas"].append(f"falta la fuente {fuente}")
                continue
            _comparar(RAIZ / "plugins" / plugin / destino, origen.read_text(encoding="utf-8"),
                      f"{plugin}/{destino}", porque, escribir, 0o644, estado)

    # compartir.json: plugin → la familia como la lista la plantilla de hallazgo, para el enlace.
    por_plugin = {}
    for f in sorted((RAIZ / "families").glob("*/familia.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        etiqueta = f"Criterio {d['sigla'].upper()} · " + ", ".join(a["nombre"] for a in d["agentes"])
        for a in d["agentes"]:
            por_plugin[a["plugin"]] = etiqueta
    compartir = json.dumps({"nota": "Lo escribe scripts/sincronizar.py desde cada familia.json; no se edita a mano. Lo lee compartir.py.",
                            "familias": {p: por_plugin[p] for p in sorted(por_plugin)}}, ensure_ascii=False, indent=2) + "\n"
    for plugin in ("criterio-portfolio",) + AGENTES_COMPARTIR:
        _comparar(RAIZ / "plugins" / plugin / "scripts" / "compartir.json", compartir, f"{plugin}/scripts/compartir.json",
                  "la familia de cada plugin, como la lista la plantilla de hallazgo", escribir, 0o644, estado)
        if plugin != "criterio-portfolio":
            texto = COMANDO_COMPARTIR.read_text(encoding="utf-8")
            _comparar(RAIZ / "plugins" / plugin / "commands" / "share-findings.md", texto, f"{plugin}/commands/share-findings.md",
                      "el mismo comando de compartir hallazgos en cada agente (decisión 0025)", escribir, 0o644, estado)

    for plantilla in sorted(PLANTILLAS.glob("*.yml")):
        texto = plantilla.read_text(encoding="utf-8")
        if "id: familia" in texto:
            _comparar(plantilla, plantilla_con_familias(texto),
                      f".github/ISSUE_TEMPLATE/{plantilla.name}",
                      "la lista de familias y agentes sale de cada familia.json", escribir, 0o644, estado)

    if estado["problemas"]:
        print()
        for x in estado["problemas"]:
            print(f"  FALLA  {x}")
        print("\nCorre  python3 scripts/sincronizar.py  para ponerlas al día.")
        return 1
    n = len(estado["tocados"])
    print(f"\n{estado['iguales']} al día" + (f", {n} actualizadas" if n else ""))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Sincroniza los scripts compartidos.")
    ap.add_argument("--check", action="store_true",
                    help="no copia; falla si alguna difiere")
    args = ap.parse_args()
    print("Scripts compartidos" + (" · solo verificación" if args.check else ""))
    return revisar(escribir=not args.check)


if __name__ == "__main__":
    sys.exit(main())
