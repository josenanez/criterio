#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Corre la verificación completa y dibuja lo que salió, por agente y en conjunto.

    python3 scripts/resultados.py             corre todo y escribe docs/pruebas.html
    python3 scripts/resultados.py --rapido    salta la regeneración del material
    python3 scripts/resultados.py --selftest  se verifica a sí mismo

Existe porque un número suelto en un README no se puede auditar y una tabla de doce
puertas no se lee. **Lo que sale de aquí es una corrida, no un dibujo:** cada cifra de la
página viene de ejecutar el mismo comando que corre `verificar.py`, contar las
comprobaciones que ese comando imprimió, y medir cuánto tardó.

Las puertas se importan de `verificar.py` a propósito. Si esta página tuviera su propia
lista, el día que alguien agregue una puerta la página seguiría diciendo que todo está
verificado con una puerta menos, **y ese es exactamente el defecto que este repositorio
no acepta.** Una puerta nueva sin dueño declarado aquí rompe la corrida.

SVG en línea y librería estándar. Una gráfica que necesita una librería de gráficas es
una gráfica que no se puede reproducir dentro de un año.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from verificar import PUERTAS  # noqa: E402

SALIDA = RAIZ / "docs" / "pruebas.html"
SALIDA_MD = RAIZ / "docs" / "pruebas.md"

# Quién responde por cada puerta. La clave es lo que identifica al comando; el orden
# importa, porque se busca la primera que aparezca en la línea de comando completa.
# Una puerta cuyo comando no case con ninguna de estas rompe la corrida, y así es como
# esta página se mantiene honesta cuando el repositorio crece.
DUENIOS = [
    ("criterio-treasury/scripts/finanzas.py", "Áurea"),
    ("criterio-finance/scripts/finanzas.py", "Clara"),
    ("evaluar.py --agente clara", "Clara"),
    ("evaluar.py --agente tomas", "Tomás"),
    ("evaluar.py --agente aurea", "Áurea"),
    ("tests/criterio-cfo/", "La familia"),
    ("criterio-legal/scripts/legal.py", "Fidel"),
    ("evaluar.py --agente fidel", "Fidel"),
    ("evaluar.py --agente constanza", "Constanza"),
    ("tests/criterio-clo/", "La familia"),
    ("criterio-assistant/scripts/asistente.py", "Ofelia"),
    ("tests/criterio-ea/", "Ofelia"),
    ("criterio-sales/scripts/ventas.py", "Augusto"),
    ("evaluar.py --agente augusto", "Augusto"),
    ("evaluar.py --agente valeria", "Valeria"),
    ("tests/criterio-cco/", "La familia"),
    ("criterio-security/scripts/seguridad.py", "Alexis"),
    ("evaluar.py --agente alexis", "Alexis"),
    ("evaluar.py --agente guillermo", "Guillermo"),
    ("evaluar.py --agente amparo", "Amparo"),
    ("tests/criterio-ciso/", "La familia"),
    ("criterio-roles/scripts/talento.py", "Norma"),
    ("evaluar.py --agente norma", "Norma"),
    ("evaluar.py --agente candido", "Cándido"),
    ("criterio-payroll/scripts/talento.py", "Mercedes"),
    ("evaluar.py --agente mercedes", "Mercedes"),
    ("tests/criterio-chro/", "La familia"),
    ("criterio-audit-plan/scripts/auditoria.py", "Prudencia"),
    ("evaluar.py --agente prudencia", "Prudencia"),
    ("evaluar.py --agente justo", "Justo"),
    ("evaluar.py --agente remedios", "Remedios"),
    ("tests/criterio-cae/", "La familia"),
    ("criterio-data-governance/scripts/datos.py", "Custodia"),
    ("evaluar.py --agente custodia", "Custodia"),
    ("evaluar.py --agente ariadna", "Ariadna"),
    ("tests/criterio-cdo/", "La familia"),
    ("criterio-risk-appetite/scripts/riesgos.py", "Severo"),
    ("evaluar.py --agente severo", "Severo"),
    ("evaluar.py --agente casandra", "Casandra"),
    ("tests/criterio-cro/", "La familia"),
    ("criterio-claims/scripts/mercadeo.py", "Lucía"),
    ("evaluar.py --agente lucia", "Lucía"),
    ("evaluar.py --agente prospero", "Próspero"),
    ("tests/criterio-cmo/", "La familia"),
    ("criterio-changes/scripts/tecnologia.py", "Fausto"),
    ("evaluar.py --agente fausto", "Fausto"),
    ("evaluar.py --agente domingo", "Domingo"),
    ("tests/criterio-cto/", "La familia"),
    ("criterio-portfolio/scripts/terminos.py", "La familia"),
    ("scripts/registro.py", "La familia"),
    ("scripts/calidad.py", "La familia"),
    ("scripts/trafico.py", "La familia"),
    ("scripts/consumo_pruebas.py", "Rostrum"),
    ("docs/img/robots_datos.py", "Rostrum"),
    ("docs/video/metodo_datos.py", "La familia"),
    ("tests/reloj_corto.py", "La familia"),
    ("tests/setup_corto.py", "La familia"),
    ("criterio-server/scripts/", "Rostrum"),
    ("tests/criterio-server/idioma_rostrum.py", "Rostrum"),
    ("criterio-portfolio/scripts/raiz.py", "La familia"),
    ("criterio-portfolio/scripts/rastro.py", "La familia"),
    ("criterio-portfolio/scripts/compartir.py", "La familia"),
    ("criterio-portfolio/scripts/informe.py", "Vera"),
    ("criterio-portfolio/scripts/portafolio.py", "Vera"),
    ("criterio-portfolio/scripts/texto.py", "Vera"),
    ("tests/criterio-portfolio/", "Vera"),
    ("criterio-project/scripts/", "Samuel"),
    ("tests/criterio-project/", "Samuel"),
    ("criterio-product/scripts/", "Alba"),
    ("tests/criterio-product/", "Alba"),
    ("tests/sintetico/", "La familia"),
    ("tests/coherencia.py", "La familia"),
    ("tests/contratos.py", "La familia"),
    ("tests/idioma.py", "La familia"),
    ("tests/banco.py", "La familia"),
    ("tests/cronograma.py", "Rostrum"),
    ("tests/ronda.py", "La familia"),
    ("scripts/validate_plugins.py", "La familia"),
    ("scripts/sincronizar.py", "La familia"),
    ("scripts/manual.py", "La familia"),
    ("scripts/industrias.py", "La familia"),
    ("scripts/paises_probados.py", "La familia"),
    ("scripts/paquetes_reales.py", "La familia"),
    ("scripts/eficiencia.py", "La familia"),
    ("scripts/cobertura.py", "La familia"),
    ("scripts/carpetas.py", "La familia"),
    ("scripts/analisis.py", "La familia"),
    ("scripts/analisis_familias.py", "La familia"),
    ("scripts/soporte.py", "La familia"),
    ("scripts/compatibilidad.py", "La familia"),
    ("scripts/hoja.py", "La familia"),
    ("scripts/familias.py", "La familia"),
    ("scripts/resultados.py", "La familia"),
    ("scripts/descargas.py", "La familia"),
    ("scripts/medicion.py", "La familia"),
    ("scripts/demo.py", "Rostrum"),
    ("scripts/youtube.py", "La familia"),
]

QUIEN = {
    "Vera": ("Agente PMO", "Del latín <i>verus</i>: lo verdadero. Dice lo que los "
                           "documentos dicen, no lo que se reporta"),
    "Samuel": ("Agente de proyecto", "«El que escuchó». Su función central es el "
                                     "compromiso dicho y no cumplido"),
    "Alba": ("Agente de producto", "El amanecer: la luz que hay antes de que se vea "
                                   "nada. Trabaja antes de que exista el proyecto"),
    "Rostrum": ("El portal", "Una tribuna. Sostiene lo que todos los agentes ya escribieron, "
                               "donde el equipo puede leerlo. No decide nada, y por eso no lleva "
                               "nombre de persona"),
    "Clara": ("Agente contralor", "De <i>clarus</i>: que los libros digan lo mismo que los "
                                  "soportes. Cierra el mes contra su evidencia"),
    "Tomás": ("Agente de FP&A", "«El gemelo»: pone el presupuesto al lado de su gemelo, "
                                "la ejecución"),
    "Áurea": ("Agente de tesorería", "De <i>aureus</i>, de oro: la caja. Pone la caja, los pagos y la "
                                      "deuda al lado de su política; no mueve dinero"),
    "Fidel": ("Agente de contratos", "De <i>fides</i>: la palabra dada. Pone lo firmado al lado "
                                     "de lo que está pasando"),
    "Constanza": ("Agente de cumplimiento", "De <i>constantia</i>: cada obligación con su "
                                            "evidencia, todos los días y no solo el de la auditoría"),
    "La familia": ("Lo que los tres comparten", "Que la documentación y el código digan "
                                                "lo mismo, que el marketplace esté "
                                                "completo, que las copias compartidas no "
                                                "se hayan separado, y que el recorrido "
                                                "encuentre los documentos sin importar "
                                                "cómo estén organizados"),
}

ORDEN = ["Vera", "Samuel", "Alba", "Rostrum", "Clara", "Tomás", "Áurea", "Fidel", "Constanza", "La familia"]

# Cómo cuenta cada script sus comprobaciones. Los selftests imprimen «ok» en minúscula y
# los calificadores «OK» en mayúscula, con sangrías distintas. Se cuentan las dos formas
# y nada más: contar cualquier línea que contenga «ok» sumaría las que dicen «ok» dentro
# de una frase, y esta página se llenaría de comprobaciones que nadie hizo.
RE_CHECK = re.compile(r"^\s+(ok|OK)\s", re.M)
RE_FALLA = re.compile(r"^\s+(FALLA|ROJO)", re.M)

CREMA, PANEL, PANEL_ALTO = '#f5f4ef', '#efeee8', '#f8f7f3'
TINTA, CUERPO, APAGADO = '#111111', '#3f4450', '#6b675f'
ORO, FILETE, FILETE_SUAVE = '#8a6327', '#c9c6bd', '#d8d5cd'
OK_, OK_FONDO = '#3f6b4a', '#e7eee7'
ERROR, ERROR_FONDO, ERROR_FILETE = '#8f3a2c', '#f3e7e3', '#ddc2ba'
INFO, INFO_FONDO, INFO_FILETE = '#3d5d75', '#e6edf3', '#cfdae3'


def duenio(cmd: list) -> str:
    linea = " ".join(str(x) for x in cmd).replace("\\", "/")
    for marca, quien in DUENIOS:
        if marca in linea:
            return quien
    raise SystemExit(
        f"puerta sin dueño declarado en scripts/resultados.py: {linea}\n"
        "Agrégala a DUENIOS. La página no se dibuja con una puerta que nadie reclama.")


def etiqueta(cmd: list) -> str:
    """El nombre corto de la puerta. Los tres plugins tienen su carpeta `scripts/`, así
    que `scripts/portafolio.py` no distingue la copia de Samuel de la fuente de Vera: cuando el
    padre es `scripts`, manda el nombre del plugin."""
    p = Path(cmd[1])
    carpeta = p.parent.name
    if carpeta == "scripts" and p.parent.parent.name.startswith("criterio-"):
        carpeta = p.parent.parent.name
    nombre = f"{carpeta}/{p.name}"
    if len(cmd) > 2 and not str(cmd[2]).startswith("-"):
        nombre += f" {cmd[2]}"
    return nombre


def correr(rapido: bool) -> list:
    filas = []
    for grupo, cmd, porque in PUERTAS:
        if rapido and grupo == "material":
            continue
        t0 = time.time()
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=RAIZ)
        ms = int((time.time() - t0) * 1000)
        salida = r.stdout + r.stderr
        filas.append({
            "grupo": grupo, "cmd": cmd, "porque": porque,
            "quien": duenio(cmd), "etiqueta": etiqueta(cmd),
            "ok": r.returncode == 0, "ms": ms,
            "checks": len(RE_CHECK.findall(salida)),
            "fallas": len(RE_FALLA.findall(salida)),
        })
        print(f"  {'verde' if r.returncode == 0 else 'ROJO '}  "
              f"{filas[-1]['etiqueta']:44} {filas[-1]['checks']:>4} comprobaciones")
    return filas


# ------------------------------------------------------------------ dibujo

def e(t) -> str:
    return html.escape(str(t if t is not None else ""))


def barras(datos: list, ancho=680, alto_fila=34) -> str:
    """Barras horizontales en SVG. Horizontales porque las etiquetas son nombres y un
    nombre girado noventa grados no se lee."""
    if not datos:
        return ""
    tope = max(v for _, v, _ in datos) or 1
    izq, alto = 150, alto_fila * len(datos) + 12
    piezas = [f'<svg viewBox="0 0 {ancho} {alto}" width="100%" height="{alto}" '
              f'role="img" aria-label="comprobaciones por agente">']
    for i, (nombre, valor, color) in enumerate(datos):
        y = i * alto_fila + 6
        largo = int((ancho - izq - 60) * valor / tope)
        piezas.append(
            f'<text x="{izq - 12}" y="{y + 15}" text-anchor="end" font-size="13" '
            f'fill="{CUERPO}" font-weight="600">{e(nombre)}</text>'
            f'<rect x="{izq}" y="{y + 2}" width="{max(largo, 2)}" height="18" rx="3" '
            f'fill="{color}"/>'
            f'<text x="{izq + max(largo, 2) + 8}" y="{y + 16}" font-size="13" '
            f'fill="{APAGADO}">{valor}</text>')
    piezas.append("</svg>")
    return "".join(piezas)


def anillo(verdes: int, rojas: int, lado=132) -> str:
    """Las puertas en verde sobre el total. Un anillo y no una torta: lo que importa es
    la fracción, y una torta de dos porciones donde una es cero es un círculo."""
    total = verdes + rojas
    r, c = lado / 2 - 12, lado / 2
    largo = 2 * 3.14159 * r
    hecho = largo * (verdes / total if total else 0)
    return (f'<svg viewBox="0 0 {lado} {lado}" width="{lado}" height="{lado}" role="img" '
            f'aria-label="{verdes} de {total} puertas en verde">'
            f'<circle cx="{c}" cy="{c}" r="{r:.1f}" fill="none" stroke="{FILETE_SUAVE}" '
            f'stroke-width="10"/>'
            f'<circle cx="{c}" cy="{c}" r="{r:.1f}" fill="none" '
            f'stroke="{OK_ if not rojas else ERROR}" stroke-width="10" '
            f'stroke-dasharray="{hecho:.1f} {largo:.1f}" stroke-linecap="round" '
            f'transform="rotate(-90 {c} {c})"/>'
            f'<text x="{c}" y="{c - 2}" text-anchor="middle" font-size="26" '
            f'font-weight="600" fill="{TINTA}">{verdes}</text>'
            f'<text x="{c}" y="{c + 16}" text-anchor="middle" font-size="11" '
            f'fill="{APAGADO}">de {total} puertas</text></svg>')


CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;background:{CREMA};color:{CUERPO};
  font:400 16px/1.55 'Inter Tight','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}}
.hoja{{max-width:960px;margin:0 auto;padding:56px 24px 96px}}
h1{{font-size:2.3rem;line-height:1.14;color:{TINTA};font-weight:500;margin:.2em 0 .1em;
  letter-spacing:-.01em}}
h2{{font-size:1.35rem;color:{TINTA};font-weight:500;margin:2.6em 0 .8em;
  padding-bottom:.4em;border-bottom:1px solid {FILETE}}}
h3{{font-size:1.05rem;color:{TINTA};font-weight:600;margin:0 0 .2em}}
.ante{{font-size:.78rem;letter-spacing:.17em;text-transform:uppercase;color:{ORO};
  font-weight:600}}
.entrada{{color:{APAGADO};margin:.6em 0 0;max-width:62ch}}
.tope{{display:flex;flex-wrap:wrap;gap:26px;align-items:center;margin:30px 0 0;
  background:{PANEL_ALTO};border:1px solid {FILETE};border-radius:10px;padding:22px 26px}}
.cifras{{display:flex;flex-wrap:wrap;gap:14px;flex:1 1 380px}}
.cifra{{flex:1 1 120px;background:{CREMA};border:1px solid {FILETE};border-radius:8px;
  padding:14px 16px}}
.cifra .n{{font-size:1.75rem;color:{TINTA};font-weight:600;line-height:1}}
.cifra .q{{font-size:.8rem;color:{APAGADO};margin-top:5px;display:block}}
.agente{{border:1px solid {FILETE};border-radius:10px;padding:22px 24px;margin:18px 0;
  background:{PANEL_ALTO}}}
.agente .rol{{font-size:.76rem;letter-spacing:.14em;text-transform:uppercase;
  color:{ORO};font-weight:600}}
.agente .que{{color:{APAGADO};font-size:.92rem;margin:.3em 0 1em;max-width:70ch}}
table{{width:100%;border-collapse:collapse;font-size:.93rem}}
th{{text-align:left;font-weight:600;color:{APAGADO};font-size:.75rem;letter-spacing:.08em;
  text-transform:uppercase;padding:8px 10px;border-bottom:1px solid {FILETE}}}
td{{padding:9px 10px;border-bottom:1px solid {FILETE_SUAVE};vertical-align:top}}
tr:last-child td{{border-bottom:none}}
td.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
td .porque{{display:block;font-size:.83rem;color:{APAGADO};margin-top:2px}}
.sem{{display:inline-block;padding:2px 9px;border-radius:4px;font-size:.76rem;
  font-weight:600;border:1px solid}}
.verde{{color:{OK_};background:{OK_FONDO};border-color:{OK_}}}
.rojo{{color:{ERROR};background:{ERROR_FONDO};border-color:{ERROR}}}
.bloque{{border:1px solid {INFO_FILETE};border-left:3px solid {INFO};background:{INFO_FONDO};
  border-radius:0 8px 8px 0;padding:18px 22px;margin:22px 0}}
.bloque h3{{margin-bottom:.4em}}
.bloque ul{{margin:.4em 0 0;padding-left:1.2em}}
.bloque li{{margin:.4em 0}}
.pie{{margin-top:56px;padding-top:18px;border-top:1px solid {FILETE};color:{APAGADO};
  font-size:.85rem}}
code{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.9em;
  background:{PANEL};padding:1px 5px;border-radius:3px;overflow-wrap:break-word}}
.tope svg{{max-width:100%;height:auto}}
@media (max-width:640px){{
  .hoja{{padding:32px 16px 72px}} h1{{font-size:1.9rem}} .agente{{padding:18px 16px}}
  .tope{{padding:18px 16px}}
  /* En un teléfono, cada puerta se lee como una ficha: cada dato con el nombre de su columna. */
  table,tbody,tr,td{{display:block;width:100%}}
  thead{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
  tr{{padding:10px 0;border-bottom:1px solid {FILETE}}}
  td{{border:0;padding:3px 0}} td.n{{text-align:left}}
  td[data-col]{{position:relative;padding-left:7.4em}}
  td[data-col]::before{{content:attr(data-col);position:absolute;left:0;top:.35em;width:6.8em;
    font-size:.75rem;letter-spacing:.04em;text-transform:uppercase;color:{APAGADO};font-weight:600}}
}}
@media print{{
  body{{background:#fff}} .hoja{{max-width:none;padding:0}}
  h2{{page-break-after:avoid}} .agente,tr{{page-break-inside:avoid}}
}}
"""

NO_PROBADO = [
    ("Estos corpus no corren la extracción; la corren las rondas",
     "Los tres corpus de esta página siembran el estado desde sus respuestas de referencia: "
     "lo que prueban es el cálculo. La cadena documento → modelo → ficha la ejercitan las "
     "rondas de punta a punta de <code>tests/evidencias/rondas/</code>, con los {comandos} "
     "comandos corridos por un agente de verdad y sus señales calificadas contra una clave "
     "que no ve. Lo que todavía no se ha ejecutado es la comparación campo por campo, "
     "<code>grade.py --fichas</code> y <code>grade.py --registros</code>."),
    ("Nada se ha corrido sobre la documentación real de una organización",
     "Todo el material es sintético y construido desde cero. Es la diferencia que protege "
     "a quien instale esto: <b>construido y verificado sobre corpus, no probado sobre "
     "documentación real.</b>"),
    ("Lo que produce el modelo no lo mide un calificador determinista",
     "Convertir ocho entrevistas en temas con sus citas, redactar un acta o un informe es "
     "trabajo del modelo. Lo que se verifica aquí es la aritmética de la que salen sus "
     "cifras, y la estructura de lo que se le pide."),
]


def estado_git() -> tuple:
    """El commit sobre el que se corrió, y si el árbol tenía cambios sin confirmar.

    Sin lo segundo, el archivo dice «sobre el commit X» y alguien va a creer que eso es
    lo que hay en X. Casi siempre no lo es: se corre antes de confirmar, que es
    precisamente cuando sirve correr.
    """
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ,
                            capture_output=True, text=True).stdout.strip() or "—"
    sucio = bool(subprocess.run(["git", "status", "--porcelain"], cwd=RAIZ,
                                capture_output=True, text=True).stdout.strip())
    return commit, sucio


def pagina(filas: list, rapido: bool) -> str:
    verdes = sum(1 for f in filas if f["ok"])
    rojas = len(filas) - verdes
    checks = sum(f["checks"] for f in filas)
    ms = sum(f["ms"] for f in filas)
    hoy = dt.date.today().isoformat()
    commit, sucio = estado_git()

    # Los dos números que la página afirma sobre el repositorio y no sobre la corrida:
    # se cuentan del disco, no se escriben a mano. Un «treinta comandos» escrito aquí
    # envejece en el primer comando que alguien agregue.
    corpus = sum(1 for g, _, _ in PUERTAS if g == "material")
    comandos = len(list((RAIZ / "plugins").glob("*/commands/*.md")))

    por_quien = {q: [f for f in filas if f["quien"] == q] for q in ORDEN}
    datos = [(q, sum(f["checks"] for f in por_quien[q]),
              ORO if q == "La familia" else OK_)
             for q in ORDEN if por_quien.get(q)]

    p = [f'<!doctype html><html lang="es"><head><meta charset="utf-8">',
         f'<meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>Criterio · resultados de las pruebas</title>',
         f'<link rel="icon" href="data:,"><style>{CSS}</style></head><body><div class="hoja"><main>',
         f'<p class="ante">Criterio · verificación</p>',
         f'<h1>Qué se probó, y qué no</h1>',
         f'<p class="entrada">Esta página sale de una corrida, no de un resumen escrito a '
         f'mano. Cada cifra viene de ejecutar el mismo comando que corre '
         f'<code>scripts/verificar.py</code> y contar las comprobaciones que ese comando '
         f'imprimió. Con la librería estándar y sin instalar nada.</p>',
         '<div class="tope">', anillo(verdes, rojas), '<div class="cifras">',
         f'<div class="cifra"><span class="n">{checks}</span>'
         f'<span class="q">comprobaciones</span></div>',
         f'<div class="cifra"><span class="n">{corpus}</span>'
         f'<span class="q">corpus, cada uno con su control negativo</span></div>',
         f'<div class="cifra"><span class="n">{ms / 1000:.1f} s</span>'
         f'<span class="q">la corrida entera</span></div>',
         '</div></div>',
         '<h2>En conjunto</h2>',
         '<p class="entrada">Comprobaciones por dueño. Los tamaños no son comparables '
         'entre sí y no pretenden serlo: Vera tiene dieciséis comandos y Rostrum es '
         'un solo servidor. Lo que dice esta gráfica es dónde está puesta '
         'la verificación.</p>',
         barras(datos)]

    for q in ORDEN:
        grupo = por_quien.get(q)
        if not grupo:
            continue
        rol, que = QUIEN[q]
        p.append(f'<div class="agente"><p class="rol">{e(rol)}</p><h3>{e(q)}</h3>'
                 f'<p class="que">{que}</p>'
                 f'<table><thead><tr><th>Puerta</th><th>Qué prueba</th>'
                 f'<th class="n">Comprob.</th><th class="n">Tiempo</th>'
                 f'<th>Estado</th></tr></thead><tbody>')
        for f in grupo:
            marca = ('<span class="sem verde">verde</span>' if f["ok"]
                     else f'<span class="sem rojo">{f["fallas"]} en rojo</span>')
            p.append(f'<tr><td data-col="Puerta"><code>{e(f["etiqueta"])}</code></td>'
                     f'<td data-col="Qué prueba">{e(f["porque"])}</td>'
                     f'<td class="n" data-col="Comprob.">{f["checks"] or "—"}</td>'
                     f'<td class="n" data-col="Tiempo">{f["ms"]} ms</td><td data-col="Estado">{marca}</td></tr>')
        p.append('</tbody></table></div>')

    p.append('<h2>Lo que esta corrida no cubre</h2>')
    p.append('<p class="entrada">Va aquí y no en un anexo. Una página de resultados que '
             'solo dice lo que pasó es publicidad; lo que la vuelve auditable es lo que '
             'dice que todavía no se sabe.</p>')
    p.append('<div class="bloque"><ul>')
    for titulo, detalle in NO_PROBADO:
        p.append(f'<li><b>{e(titulo)}.</b> {detalle.format(comandos=comandos)}</li>')
    p.append('</ul></div>')

    p.append(f'</main><footer class="pie"><p>Corrida del {hoy} · commit <code>{e(commit)}</code>'
             f'{" · con cambios sin confirmar" if sucio else ""} · '
             f'{"sin regenerar el material sintético" if rapido else "material sintético regenerado en esta corrida"}.</p>'
             f'<p>Reproducirlo: <code>python3 scripts/resultados.py</code>. El detalle de '
             f'qué prueba cada corpus y qué no, en las tres páginas de evidencia bajo '
             f'<code>tests/</code>.</p></footer>')
    p.append('</div></body></html>')
    return "".join(p)


# ─────────────────────────────────────────────────────────────────────────────
# El resultado por agente
#
# La página combinada sirve para mirar el conjunto. Pero el que instala `criterio-project`
# no instala el conjunto: instala un agente, y lo que necesita saber es qué se probó de
# **ese**. Por eso además de la página hay un archivo por agente, en markdown, dentro de
# su carpeta de pruebas — markdown porque se lee en GitHub sin descargar nada.

PLUGIN_DE = {
    "Vera": "criterio-portfolio",
    "Rostrum": "criterio-server",
    "Samuel": "criterio-project",
    "Alba": "criterio-product",
    "Clara": "criterio-finance",
    "Tomás": "criterio-budget",
    "Áurea": "criterio-treasury",
    "Fidel": "criterio-legal",
    "Constanza": "criterio-compliance",
    "Ofelia": "criterio-assistant",
    "Augusto": "criterio-sales",
    "Valeria": "criterio-revenue",
    "Alexis": "criterio-security",
    "Guillermo": "criterio-vulnerability",
    "Amparo": "criterio-resilience",
    "Norma": "criterio-roles",
    "Cándido": "criterio-talent",
    "Mercedes": "criterio-payroll",
    "Prudencia": "criterio-audit-plan",
    "Justo": "criterio-audit-work",
    "Remedios": "criterio-remediation",
    "Custodia": "criterio-data-governance",
    "Ariadna": "criterio-data-quality",
    "Severo": "criterio-risk-appetite",
    "Casandra": "criterio-risk-events",
    "Lucía": "criterio-claims",
    "Próspero": "criterio-campaigns",
    "Fausto": "criterio-changes",
    "Domingo": "criterio-assets",
}

# Qué no cubre la corrida de cada agente. Va en el mismo archivo que los resultados y no
# en un anexo: un resultado de pruebas que solo dice lo que pasó es publicidad.
def comandos_ejercitados(plugin: str) -> tuple:
    """Cuántos comandos de este agente corrió un agente de verdad, según el registro.

    Estaba escrito a mano —«los diecisiete comandos no se han corrido»— y siguió
    diciéndolo el día en que se corrieron tres. Una página de resultados que no se puede
    equivocar es la que se genera de lo que hay.
    """
    cmds = sorted(c.stem for c in (RAIZ / "plugins" / plugin / "commands").glob("*.md"))
    reg = RAIZ / "tests" / "evidencias" / "registro.json"
    filas = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else []
    mios = [f for f in filas if f["comando"] in cmds]
    corridos = {f["comando"] for f in mios}
    return cmds, sorted(corridos), mios


def ronda_reciente() -> tuple:
    """La ronda de punta a punta más reciente con revisión publicada, y sus filas por
    industria. Volvió a pasar lo mismo que con el registro: la página decía «0 de 9»
    con seis rondas publicadas, porque solo miraba el registro de antes de las rondas."""
    base = RAIZ / "tests" / "evidencias" / "rondas"
    rondas = sorted((d for d in base.glob("ronda-*") if any(d.glob("*/revision.json"))),
                    key=lambda d: int(d.name.split("-")[1])) if base.exists() else []
    if not rondas:
        return None, {}
    r = rondas[-1]
    return r.name, {d.parent.name: json.loads(d.read_text(encoding="utf-8")).get("filas") or []
                    for d in sorted(r.glob("*/revision.json"))}


def bloque_ronda(plugin: str) -> tuple:
    cmds = sorted(c.stem for c in (RAIZ / "plugins" / plugin / "commands").glob("*.md"))
    nombre, por_ind = ronda_reciente()
    if not nombre:
        return [], set()
    p, vistos = [], set()
    filas = []
    for c in cmds:
        suyas = [(e, f) for e, fs in por_ind.items() for f in fs if f.get("comando") == c]
        if not suyas:
            continue
        vistos.add(c)
        terminaron = sum(1 for _, f in suyas if f.get("termino"))
        cumplen = sum(1 for _, f in suyas if f.get("termino") and f.get("contrato"))
        t_ = [f["segundos"] for _, f in suyas if f.get("segundos")]
        filas.append(f"| `/{plugin}:{c}` | {terminaron} de {len(por_ind)} | {cumplen} de {len(por_ind)} "
                     f"| {f'{min(t_)}–{max(t_)} s' if t_ else '—'} |")
    if not vistos:
        return [], set()
    todos = sum(1 for c in vistos if all(f.get("termino") and f.get("contrato")
                                         for fs in por_ind.values() for f in fs if f.get("comando") == c))
    p += [f"**{len(vistos)} de {len(cmds)}** corrieron en la {nombre.replace('-', ' ')} con el plugin "
          f"instalado desde cero, en {len(por_ind)} industrias; **{todos}** cumplieron su contrato "
          f"en todas. El detalle de cada corrida, con lo que mostró el comando, está en "
          f"[`tests/evidencias/rondas/{nombre}/`](../evidencias/rondas/{nombre}/).", "",
          "| Comando | Terminó | Cumplió su contrato | Tiempo |", "|---|---|---|---:|", *filas, ""]
    return p, vistos


def bloque_comandos(plugin: str) -> list:
    cmds, corridos, filas = comandos_ejercitados(plugin)
    ronda, en_ronda = bloque_ronda(plugin)
    p = ["## Los comandos, corridos por un agente de verdad", ""]
    if ronda:
        p += ronda
        faltan = [c for c in cmds if c not in en_ronda and c not in corridos]
        if faltan:
            p += [f"**Sin evidencia todavía, y por eso sin probar:** "
                  + ", ".join(f"`{c}`" for c in faltan), ""]
        if not corridos:
            return p
        p += ["### Antes de las rondas", ""]
    else:
        p += [f"**{len(corridos)} de {len(cmds)}.** Un comando sin evidencia registrada no se "
              f"probó: no se cuenta como aprobado y no se redondea. Los verificados como "
              f"estructura —existen, declaran, y no invocan un skill que no esté— son otra "
              f"cosa.", ""]
    if not corridos:
        p += ["Ninguno todavía. La evidencia se registra con "
              "`tests/sintetico/evidencia.py`.", ""]
        return p
    p += ["| Comando | Días | Documentos | Tiempo | Hallazgos | De dónde sale |",
          "|---|---|---:|---:|---:|---|"]
    for c in corridos:
        de_el = [f for f in filas if f["comando"] == c]
        dias = ", ".join(str(f["dia"]) for f in de_el)
        docs = max((f["documentos"] or 0) for f in de_el) or "—"
        hall = max((f["hallazgos"] or 0) for f in de_el)
        t_ = [f["segundos"] for f in de_el if f.get("segundos")]
        medidas = sum(1 for f in de_el if f.get("origen") == "corrida del agente")
        fuente = (f"medida por la corrida ({medidas}/{len(de_el)})" if medidas
                  else "anotada a mano")
        con_salida = next((f for f in de_el if f.get("salida")), None)
        etiq = (f"[`/{plugin}:{c}`]({'../' + con_salida['salida'].split('tests/')[-1]})"
                if con_salida else f"`/{plugin}:{c}`")
        p.append(f"| {etiq} | {dias} | {docs} "
                 f"| {f'{min(t_)}–{max(t_)} s' if t_ else '—'} | {hall} | {fuente} |")
    p += ["", "**Las cifras que salen de la corrida las midió el agente**, no las "
              "transcribió nadie: `portafolio.py corrida` cuenta los proyectos, los "
              "hallazgos por señal, los documentos releídos y el tiempo. Una cifra "
              "tecleada mide la transcripción de quien conduce la prueba, y eso la vicia.",
          ""]
    notas = [(f["comando"], f["nota"]) for f in filas if f.get("nota")]
    if notas:
        p += ["| Comando | Qué dejó ver |", "|---|---|"]
        vistos = set()
        for c, n_ in notas:
            if c not in vistos:
                p.append(f"| `{c}` | {n_} |")
                vistos.add(c)
        p.append("")
    faltan = [c for c in cmds if c not in corridos and not ronda]
    if faltan:
        p += [f"**Sin evidencia todavía, y por eso sin probar:** "
              + ", ".join(f"`{c}`" for c in faltan), ""]
    mudas = [f["comando"] for f in filas if not f.get("no_supo")]
    if mudas:
        p += ["**Corridas en que el agente no dijo que algo no estuviera dicho:** "
              + ", ".join(f"`{c}`" for c in sorted(set(mudas)))
              + ". Sobre material con huecos plantados, eso es señal de que rellenó.", ""]
    return p


NO_CUBRE = {
    "criterio-portfolio": [
        ("Este corpus no corre la extracción; la corren las rondas",
         "El estado se siembra copiando `expected/fichas/`. La cadena documento → modelo → "
         "ficha la ejercitan las rondas de punta a punta, donde las señales de Vera se "
         "califican contra una clave que no ve. La comparación campo por campo, "
         "`grade.py --fichas`, todavía no se ha ejecutado."),
        ("Nada se ha corrido sobre la documentación real de una organización",
         "Todo el material es sintético y construido desde cero."),
    ],
    "criterio-project": [
        ("Este corpus no corre la extracción; la corren las rondas",
         "El corpus siembra las fichas. En las rondas de punta a punta Samuel lee seis "
         "comités y las notas del día, y se califican sus compromisos y su fecha de cierre. "
         "La comparación campo por campo, `grade.py --fichas`, todavía no se ha ejecutado."),
        ("La agenda, el acta y el informe no se califican con esto",
         "Lo que producen es redacción sobre la minuta, y un calificador determinista no "
         "la mide. Lo que sí se verifica es la aritmética de la que salen sus cifras."),
        ("La ficha publicada y su contraste corren de punta a punta en cada ronda",
         "Samuel publica con `/criterio-project:pm-publish` y Vera la lee en su barrido; "
         "desde la ronda 6 la clave calcula el contraste esperado desde la ficha publicada."),
    ],
    "criterio-product": [
        ("Este corpus no corre la extracción; la corren las rondas",
         "El corpus siembra los registros. En las rondas de punta a punta Alba arma su "
         "ficha y su registro desde lo escrito, y se califican las alertas sobre su "
         "producto. La comparación campo por campo, `grade.py --registros`, todavía no se "
         "ha ejecutado."),
        ("La síntesis de descubrimiento no se puede calificar con esto",
         "Convertir ocho entrevistas en temas con sus citas es trabajo del modelo. Las "
         "entrevistas del corpus llevan el conteo explícito —«6 de 8»— para que el día "
         "que se califique haya contra qué."),
        ("El barrido normativo no se prueba en ninguna parte",
         "Su salida depende de conocimiento externo al repositorio, y su regla dura —*no "
         "dice si cumple*— no se puede verificar con una aserción."),
    ],
}

_CFO_NO_CUBRE = [
    ("La extracción del agente la prueba la ronda, no esta corrida",
     "Esta corrida escribe en la ficha lo que el agente tendría que extraer —el estado declarado, "
     "las actas, lo que dice cada área— y prueba el motor con esa extracción. Que el agente la haga "
     "bien sobre los mismos documentos lo prueba la ronda con el agente."),
    ("Nada se ha corrido sobre la contabilidad real de una organización",
     "Todo el material es sintético y construido desde cero, con la estructura oficial de cada factura."),
]
NO_CUBRE["criterio-finance"] = _CFO_NO_CUBRE + [
    ("En Ecuador, los comprobantes que no son factura se identifican y no se cruzan",
     "Los campos de valor de la nota de crédito y de los demás tipos del SRI no están verificados "
     "en su fuente (F-09): se identifican por la clave de acceso y quedan fuera del cruce."),
    ("En México, el folio fiscal (UUID) del Timbre Fiscal Digital no se lee",
     "Su estándar no está en los documentos verificados (F-19): el CFDI se identifica por el RFC del emisor, "
     "la serie y el folio, y sin ellos por el emisor, la fecha y el total."),
]
NO_CUBRE["criterio-budget"] = list(_CFO_NO_CUBRE)
NO_CUBRE["criterio-treasury"] = list(_CFO_NO_CUBRE)
_CLO_NO_CUBRE = [
    ("La extracción del agente la prueba la ronda, no esta corrida",
     "Esta corrida escribe en la ficha lo que el agente tendría que extraer —cada contrato con sus "
     "fechas, firmantes, otrosíes, garantías y obligaciones; lo que declara el informe del periodo; "
     "la norma que trae un boletín— y prueba el motor con esa extracción. Que el agente la haga bien "
     "sobre los mismos documentos lo prueba la ronda con el agente."),
    ("Nada se ha corrido sobre los contratos ni la matriz de una organización real",
     "Todo el material es sintético y construido desde cero; las normas que cita son ficticias."),
    ("Ningún criterio jurídico se prueba aquí, porque ninguno se emite",
     "El motor compara fechas, montos y facultades con lo que dicen los documentos y la matriz de la "
     "organización. Que no opine sobre la validez de un contrato es una regla de los comandos; la "
     "ronda con el agente es la que la pone a prueba."),
]
NO_CUBRE["criterio-server"] = [
    ("El mapa de las tres familias no se ha corrido sobre una organización",
     "Lo prueba su selftest sobre una carpeta sintética con la PMO, la CFO y la CLO. Las rondas de la "
     "familia PMO levantan Rostrum de punta a punta; las de las otras familias, todavía no."),
    ("La autenticación no se prueba porque no existe",
     "Rostrum no autentica, a propósito: se publica detrás del control de acceso de la organización."),
]
NO_CUBRE["criterio-legal"] = list(_CLO_NO_CUBRE)
NO_CUBRE["criterio-assistant"] = [
    ("La extracción de la agente la prueba la ronda, no esta corrida",
     "Esta corrida escribe en cada ficha lo que la agente tendría que extraer —los acuerdos y los compromisos "
     "del acta, las decisiones con sus opciones, lo que pide cada correo— y prueba el motor con esa extracción. "
     "Que la agente la haga bien sobre los mismos documentos lo prueba la ronda con la agente."),
    ("Nada se ha corrido sobre la agenda ni el correo de una oficina real",
     "Todo es sintético. Ofelia procesa exportaciones, no cuentas: la conexión directa al calendario o al "
     "correo es otra decisión, con su revisión de privacidad."),
    ("Las repeticiones del .ics que no soporta se declaran, no se prueban",
     "FREQ DAILY, WEEKLY y MONTHLY por día del mes, con INTERVAL, COUNT, UNTIL, BYDAY semanal, EXDATE y "
     "RECURRENCE-ID. Una regla más compleja se declara como no soportada en el informe."),
]
NO_CUBRE["criterio-compliance"] = list(_CLO_NO_CUBRE)
_CSO_NO_CUBRE = [
    ("La extracción del agente la prueba la ronda, no esta corrida",
     "Esta corrida escribe en la ficha lo que el agente tendría que extraer —cada documento de evidencia con "
     "su oportunidad y su tipo, el pronóstico comprometido del acta, cada cotización con su descuento y su "
     "aprobación— y prueba el motor con esa extracción. Que el agente la haga bien sobre los mismos documentos "
     "lo prueba la ronda con los agentes, que es el siguiente paso de la familia."),
    ("Nada se ha corrido sobre el CRM de una organización real",
     "Todo el material es sintético: las exportaciones de Salesforce y de HubSpot siguen los campos que "
     "verifica su fuente, pero no salen de una cuenta real."),
    ("Microsoft Dynamics y Zoho no se procesan todavía",
     "Están en la hoja de ruta, cada uno con su fuente verificada; hoy entran como cualquier CRM, con su "
     "mapeo de columnas."),
]
NO_CUBRE["criterio-sales"] = list(_CSO_NO_CUBRE)
NO_CUBRE["criterio-revenue"] = list(_CSO_NO_CUBRE)
_CISO_NO_CUBRE = [
    ("La extracción del agente la prueba la ronda, no esta corrida",
     "Esta corrida escribe en la ficha lo que el agente tendría que extraer —la evidencia de cada control, las "
     "revisiones y las evaluaciones, cada incidente con su línea de tiempo y sus notificaciones, cada prueba— y "
     "los plazos que el setup toma de cada política, y prueba el motor con esa extracción. Que el agente la haga "
     "bien sobre los mismos documentos lo prueba la ronda con los agentes, que es el siguiente paso de la familia."),
    ("Nada se ha corrido sobre la documentación de seguridad de una organización real",
     "Todo el material es sintético, y sus CVE llevan el año 2099 para que ninguno se confunda con una "
     "vulnerabilidad real."),
    ("Los formatos propios de un escáner no se procesan todavía",
     "Tenable, Qualys, Rapid7 y Microsoft Defender están en la hoja de ruta, cada uno con su fuente verificada; "
     "hoy entran como cualquier CSV o Excel, con su mapeo de columnas."),
]
for _p in ("criterio-security", "criterio-vulnerability", "criterio-resilience"):
    NO_CUBRE[_p] = list(_CISO_NO_CUBRE)
_CHRO_NO_CUBRE = [
    ("Todavía no hay una ronda con los agentes",
     "El motor se prueba con la ficha correcta, la de la clave. Que el agente procese el perfil y la hoja de vida y no copie el "
     "dato protegido lo prueba la ronda, que viene en la 0.2.0."),
    ("El estándar del material es sintético",
     "Tiene la forma exacta de la descarga de la CUOC 2026 y de O*NET 31.0; la descarga real se procesó fuera del repositorio."),
]
for _p in ("criterio-roles", "criterio-talent"):
    NO_CUBRE[_p] = list(_CHRO_NO_CUBRE)
NO_CUBRE["criterio-payroll"] = [
    ("Todavía no hay nóminas reales",
     "El motor y la ronda 15 con la agente se probaron con el material sintético de Colombia (junio), Ecuador y Perú (noviembre) y una "
     "entidad de control, con su clave: 19 de 19. La nómina de una organización concreta llega con los paquetes reales de nómina."),
    ("Solo calcula con las reglas verificadas",
     "Las reglas por verificar en su fuente oficial —parafiscales, cesantías, décimos, fondos de reserva, CTS, asignación familiar— "
     "no se calculan: el reporte las dice como no procesadas, con su norma."),
]
_CAE_NO_CUBRE = [
    ("Todavía no hay una ronda con los agentes",
     "El motor se prueba con la ficha correcta, la de la clave. Que el agente procese las actas, los papeles, los informes y las "
     "evidencias y los registre bien lo prueba la ronda, que viene en la 0.2.0."),
    ("Las exportaciones del material no son las de una herramienta de auditoría",
     "Son tablas con columnas en español; las de TeamMate+, AuditBoard, Ideagen o SAP Audit Management se mapean en el setup y "
     "entran con una exportación real."),
]
for _p in ("criterio-audit-plan", "criterio-audit-work", "criterio-remediation"):
    NO_CUBRE[_p] = list(_CAE_NO_CUBRE)
_CDO_NO_CUBRE = [
    ("La extracción de las políticas, los plazos, los términos y las cifras de los informes",
     "El motor se prueba con la ficha correcta, la de la clave. Que la agente procese los documentos escritos y los registre bien "
     "lo prueba la ronda, que viene en la 0.2.0."),
    ("Las exportaciones del material no son las de un catálogo de datos",
     "Son tablas con columnas en español; las de Collibra, Alation, Microsoft Purview o Informatica se mapean en el setup y entran "
     "con una exportación real."),
    ("La ley de cada país sobre el registro de bases de datos personales",
     "Está por verificar, país por país; el material compara el catálogo con el registro de la organización."),
]
for _p in ("criterio-data-governance", "criterio-data-quality"):
    NO_CUBRE[_p] = list(_CDO_NO_CUBRE)
_CRO_NO_CUBRE = [
    ("La extracción de la declaración, los excesos aprobados y las acciones de las actas",
     "El motor se prueba con la ficha correcta, la de la clave. Que el agente procese los documentos escritos y los registre bien "
     "lo prueba la ronda, que viene en la 0.2.0."),
    ("Las exportaciones del material no son las de una herramienta de gestión de riesgos",
     "Son tablas con columnas en español y en portugués; las de cada herramienta se mapean en el setup y entran con una exportación real."),
    ("El texto del Capítulo XXXI de la Superintendencia Financiera y COSO ERM",
     "Están por verificar y no sostienen ninguna señal."),
]
for _p in ("criterio-risk-appetite", "criterio-risk-events"):
    NO_CUBRE[_p] = list(_CRO_NO_CUBRE)
_CMO_NO_CUBRE = [
    ("La extracción de las afirmaciones, los soportes, las promociones y los resultados del informe",
     "El motor se prueba con la ficha correcta, la de la clave. Que el agente procese los documentos escritos y los registre bien "
     "lo prueba la ronda, que viene en la 0.2.0."),
    ("Las exportaciones del material no son las de una plataforma de pauta",
     "Son tablas con columnas en español; las de Google Ads, Meta o LinkedIn se mapean en el setup y entran con una exportación real."),
    ("La ley de publicidad de cada país fuera de Colombia",
     "Está por verificar y no sostiene ninguna señal."),
]
for _p in ("criterio-claims", "criterio-campaigns"):
    NO_CUBRE[_p] = list(_CMO_NO_CUBRE)
_CTO_NO_CUBRE = [
    ("La extracción de las aprobaciones y las revisiones de las actas, las excepciones y los niveles de servicio de los contratos",
     "El motor se prueba con la ficha correcta, la de la clave. Que el agente procese los documentos escritos y los registre bien "
     "lo prueba la ronda, que viene en la 0.2.0."),
    ("Las exportaciones del material no son las de una herramienta de gestión del servicio ni de la nube",
     "Son tablas con columnas en español; las de ServiceNow, Jira, Flexera o la facturación de AWS, Azure y Google Cloud se mapean en el setup "
     "y entran con una exportación real."),
    ("La norma de la tecnología y de la nube fuera de Colombia",
     "Está por verificar y no sostiene ninguna señal."),
]
for _p in ("criterio-changes", "criterio-assets"):
    NO_CUBRE[_p] = list(_CTO_NO_CUBRE)

QUE_ES = {
    "criterio-portfolio": ("Vera", "el agente de la PMO"),
    "criterio-server": ("Rostrum", "el portal de todas las familias"),
    "criterio-project": ("Samuel", "el agente del gerente de proyecto"),
    "criterio-product": ("Alba", "el agente del gerente de producto"),
    "criterio-finance": ("Clara", "la agente contralora de la familia CFO"),
    "criterio-budget": ("Tomás", "el agente de FP&A de la familia CFO"),
    "criterio-treasury": ("Áurea", "la agente de tesorería de la familia CFO"),
    "criterio-legal": ("Fidel", "el agente de contratos de la familia CLO"),
    "criterio-compliance": ("Constanza", "la agente de cumplimiento de la familia CLO"),
    "criterio-assistant": ("Ofelia", "la asistente ejecutiva de la familia EA"),
    "criterio-sales": ("Augusto", "el agente del pronóstico de la familia CCO"),
    "criterio-revenue": ("Valeria", "la agente de la venta a la factura de la familia CCO"),
    "criterio-security": ("Alexis", "el agente del gobierno y los controles de la familia CISO"),
    "criterio-vulnerability": ("Guillermo", "el agente de las vulnerabilidades de la familia CISO"),
    "criterio-resilience": ("Amparo", "la agente de la respuesta y la recuperación de la familia CISO"),
    "criterio-roles": ("Norma", "la agente de los perfiles de cargo de la familia CHRO"),
    "criterio-talent": ("Cándido", "el agente de la selección de la familia CHRO"),
    "criterio-payroll": ("Mercedes", "la agente de la nómina de la familia CHRO"),
    "criterio-audit-plan": ("Prudencia", "la agente del plan de auditoría de la familia CAE"),
    "criterio-audit-work": ("Justo", "el agente de los trabajos de auditoría de la familia CAE"),
    "criterio-remediation": ("Remedios", "la agente del seguimiento de los hallazgos de la familia CAE"),
    "criterio-data-governance": ("Custodia", "la agente del gobierno de los datos de la familia CDO"),
    "criterio-data-quality": ("Ariadna", "la agente de la calidad y el linaje de la familia CDO"),
    "criterio-risk-appetite": ("Severo", "el agente del apetito por riesgo de la familia CRO"),
    "criterio-risk-events": ("Casandra", "la agente de los indicadores y los eventos de la familia CRO"),
    "criterio-claims": ("Lucía", "la agente de lo que se anuncia de la familia CMO"),
    "criterio-campaigns": ("Próspero", "el agente de lo que se invierte de la familia CMO"),
    "criterio-changes": ("Fausto", "el agente de los cambios y el servicio de la familia CTO"),
    "criterio-assets": ("Domingo", "el agente de los activos y los proveedores de la familia CTO"),
}


# El material de las familias CFO y CLO es de la familia, no de cada agente.
EVIDENCIA_DE = {"criterio-finance": "../criterio-cfo/EVIDENCIA.md", "criterio-budget": "../criterio-cfo/EVIDENCIA.md",
                "criterio-treasury": "../criterio-cfo/EVIDENCIA.md",
                "criterio-legal": "../criterio-clo/EVIDENCIA.md", "criterio-compliance": "../criterio-clo/EVIDENCIA.md",
                "criterio-assistant": "../criterio-ea/EVIDENCIA.md",
                "criterio-sales": "../criterio-cco/EVIDENCIA.md", "criterio-revenue": "../criterio-cco/EVIDENCIA.md",
                "criterio-security": "../criterio-ciso/EVIDENCIA.md", "criterio-vulnerability": "../criterio-ciso/EVIDENCIA.md",
                "criterio-resilience": "../criterio-ciso/EVIDENCIA.md",
                "criterio-roles": "../criterio-chro/EVIDENCIA.md", "criterio-talent": "../criterio-chro/EVIDENCIA.md", "criterio-payroll": "../criterio-chro/EVIDENCIA.md",
                "criterio-audit-plan": "../criterio-cae/EVIDENCIA.md", "criterio-audit-work": "../criterio-cae/EVIDENCIA.md",
                "criterio-remediation": "../criterio-cae/EVIDENCIA.md",
                "criterio-data-governance": "../criterio-cdo/EVIDENCIA.md", "criterio-data-quality": "../criterio-cdo/EVIDENCIA.md",
                "criterio-risk-appetite": "../criterio-cro/EVIDENCIA.md", "criterio-risk-events": "../criterio-cro/EVIDENCIA.md",
                "criterio-claims": "../criterio-cmo/EVIDENCIA.md", "criterio-campaigns": "../criterio-cmo/EVIDENCIA.md",
                "criterio-changes": "../criterio-cto/EVIDENCIA.md", "criterio-assets": "../criterio-cto/EVIDENCIA.md"}


def por_agente(filas: list, rapido: bool) -> list:
    """Escribe un RESULTADOS.md por agente y devuelve las rutas."""
    hoy = dt.date.today().isoformat()
    commit, sucio = estado_git()
    familia = [f for f in filas if f["quien"] == "La familia"]
    escritos = []

    for plugin, (nombre, que) in QUE_ES.items():
        suyas = [f for f in filas if PLUGIN_DE.get(f["quien"]) == plugin]
        if not suyas:
            continue
        checks = sum(f["checks"] for f in suyas)
        rojas = [f for f in suyas if not f["ok"]]
        destino = RAIZ / "tests" / plugin / "RESULTADOS.md"

        p = [f"# Resultado de las pruebas · {nombre}", "",
             f"**{que}** · plugin `{plugin}`", "",
             f"Corrida del {hoy}, sobre el commit `{commit}`"
             f"{', con cambios en el árbol todavía sin confirmar' if sucio else ''}"
             f"{' (sin regenerar el material sintético)' if rapido else ''}. "
             f"**{len(suyas)} puertas · {checks} comprobaciones · "
             f"{'todas en verde' if not rojas else f'{len(rojas)} en rojo'}.**", "",
             "> Este archivo lo escribe `python3 scripts/resultados.py` desde una corrida "
             "real. No se edita a mano: la corrida siguiente lo reemplaza.", "",
             "## Lo que se corrió", "",
             "| Puerta | Qué prueba | Comprob. | Tiempo | |",
             "|---|---|---:|---:|---|"]
        for f in suyas:
            marca = "verde" if f["ok"] else f"**{f['fallas']} EN ROJO**"
            p.append(f"| `{f['etiqueta']}` | {f['porque']} | {f['checks'] or '—'} | "
                     f"{f['ms']} ms | {marca} |")

        p += ["", "Una puerta sin comprobaciones no es una puerta vacía: **genera el "
              "material sintético** o verifica una estructura completa, y falla entera "
              "si algo no está.", "",
              "## Lo que esta corrida no cubre", "",
              "Va aquí y no en un anexo. Un resultado de pruebas que solo dice lo que "
              "pasó es publicidad; lo que lo vuelve auditable es lo que dice que todavía "
              "no se sabe.", ""]
        for titulo, detalle in NO_CUBRE.get(plugin, []):
            p.append(f"- **{titulo}.** {detalle}")

        p += [""] + bloque_comandos(plugin)

        p += ["", "## Qué material se usó, y qué prueba cada pieza", "",
              f"El detalle del corpus —qué planta cada proyecto o producto, por qué, y "
              f"cuál es su control negativo— está en "
              f"[`EVIDENCIA.md`]({EVIDENCIA_DE.get(plugin, 'EVIDENCIA.md')}), que se escribe a mano y no se genera.", "",
              "**El control negativo es la mitad del valor de estas pruebas.** Un agente "
              "que encuentra hallazgos donde no los hay es un generador de ruido, y eso "
              "no se detecta mirando solo los casos que sí fallan.", "",
              "## Y lo que se verifica para toda la familia", "",
              "| Puerta | Qué prueba | Comprob. | |", "|---|---|---:|---|"]
        for f in familia:
            marca = "verde" if f["ok"] else f"**{f['fallas']} EN ROJO**"
            p.append(f"| `{f['etiqueta']}` | {f['porque']} | {f['checks'] or '—'} | "
                     f"{marca} |")
        p += ["", "El conjunto de los tres agentes, en "
              "[`docs/pruebas.md`](../../docs/pruebas.md) — y con gráficas, para abrir en "
              "un navegador, en [`pruebas.html`](../../docs/pruebas.html). Todo corre con "
              "la librería estándar y sin instalar nada.", ""]

        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("\n".join(p), encoding="utf-8")
        escritos.append(destino)
    return escritos


# ─────────────────────────────────────────────────────────────────────────────
# El conjunto, en markdown
#
# La página con gráficas es HTML, y GitHub no la muestra: la sirve como código fuente.
# Quien llega al repositorio desde un enlace no va a clonar nada para ver cómo salió una
# corrida, así que el mismo contenido va también en markdown. La gráfica de barras se
# dibuja con el carácter de bloque, que es lo único que un markdown puede dibujar sin
# depender de nada.

BLOQUE = "█"


def barra_texto(valor: int, tope: int, ancho: int = 28) -> str:
    return BLOQUE * max(1, round(ancho * valor / tope)) if tope else ""


def pagina_md(filas: list, rapido: bool) -> str:
    hoy = dt.date.today().isoformat()
    commit, sucio = estado_git()
    verdes = sum(1 for f in filas if f["ok"])
    rojas = len(filas) - verdes
    checks = sum(f["checks"] for f in filas)
    ms = sum(f["ms"] for f in filas)
    corpus = sum(1 for g, _, _ in PUERTAS if g == "material")
    comandos = len(list((RAIZ / "plugins").glob("*/commands/*.md")))

    por_quien = {q: [f for f in filas if f["quien"] == q] for q in ORDEN}
    datos = [(q, sum(f["checks"] for f in por_quien[q]))
             for q in ORDEN if por_quien.get(q)]
    tope = max((v for _, v in datos), default=1)

    p = ["# Qué se probó, y qué no", "",
         "Esta página sale de una corrida, no de un resumen escrito a mano. Cada cifra viene "
         "de ejecutar el mismo comando que corre `scripts/verificar.py` y contar las "
         "comprobaciones que ese comando imprimió. Con la librería estándar y sin instalar "
         "nada.", "",
         f"Corrida del {hoy}, sobre el commit `{commit}`"
         f"{', con cambios en el árbol todavía sin confirmar' if sucio else ''}"
         f"{' (sin regenerar el material sintético)' if rapido else ''}.", "",
         f"**{verdes} de {len(filas)} puertas en verde · {checks} comprobaciones · "
         f"{corpus} corpus, cada uno con su control negativo · {ms / 1000:.1f} s la corrida "
         f"entera.**", "",
         "> La versión con gráficas, para abrir en un navegador, está en "
         "[`pruebas.html`](pruebas.html). Esta es la misma corrida, legible en GitHub.", "",
         "## En conjunto", "",
         "Comprobaciones por dueño. Los tamaños no son comparables entre sí y no pretenden "
         "serlo: lo que dice esta gráfica es dónde está puesta la verificación.", "",
         "| Dueño | | Comprob. |", "|---|---|---:|"]
    for quien, valor in datos:
        p.append(f"| **{quien}** | `{barra_texto(valor, tope)}` | {valor} |")

    for quien in ORDEN:
        grupo = por_quien.get(quien)
        if not grupo:
            continue
        rol, que = QUIEN[quien]
        p += ["", f"## {quien} · {rol}", "", f"{que.replace('<i>', '*').replace('</i>', '*')}.",
              "", "| Puerta | Qué prueba | Comprob. | Tiempo | |",
              "|---|---|---:|---:|---|"]
        for f in grupo:
            marca = "verde" if f["ok"] else f"**{f['fallas']} EN ROJO**"
            p.append(f"| `{f['etiqueta']}` | {f['porque']} | {f['checks'] or '—'} | "
                     f"{f['ms']} ms | {marca} |")
        plugin = PLUGIN_DE.get(quien)
        if plugin:
            p += ["", f"Su análisis propio, con qué material se usó y qué no cubre, en "
                      f"[`tests/{plugin}/RESULTADOS.md`](../tests/{plugin}/RESULTADOS.md)."]

    p += ["", "## Lo que esta corrida no cubre", "",
          "Va aquí y no en un anexo. Una página de resultados que solo dice lo que pasó es "
          "publicidad; lo que la vuelve auditable es lo que dice que todavía no se sabe.", ""]
    for titulo, detalle in NO_PROBADO:
        limpio = (detalle.format(comandos=comandos)
                  .replace("<code>", "`").replace("</code>", "`")
                  .replace("<b>", "**").replace("</b>", "**"))
        p.append(f"- **{titulo}.** {limpio}")

    p += ["", "---", "", "Reproducirlo: `python3 scripts/resultados.py`. El detalle de qué "
          "prueba cada corpus y qué no, en las tres páginas de evidencia bajo `tests/`.", ""]
    return "\n".join(p)


# ---------------------------------------------------------------- selftest

def selftest() -> int:
    fallas = []

    def ok(cond, que):
        if not cond:
            fallas.append(que)
        print(f"  {'ok  ' if cond else 'FALLA'} {que}")

    print("\nCada puerta tiene dueño")
    for _, cmd, _ in PUERTAS:
        duenio(cmd)
    ok(True, f"las {len(PUERTAS)} puertas de verificar.py tienen dueño declarado")

    print("\nContar comprobaciones")
    ok(len(RE_CHECK.findall("  ok   algo\n  FALLA otra\n   OK  tercera\n")) == 2,
       "cuenta las dos formas de escribir una comprobación y no la falla")
    ok(len(RE_CHECK.findall("esto dice ok en medio de una frase\n")) == 0,
       "y no cuenta un «ok» dentro de una frase")
    ok(len(RE_FALLA.findall("  FALLA algo\n  ok bien\n")) == 1, "y cuenta las fallas")

    print("\nEl dibujo")
    ok('viewBox' in barras([("Vera", 10, OK_)]), "las barras salen en SVG")
    ok(barras([]) == "", "sin datos no se dibuja una gráfica vacía")
    a = anillo(3, 0)
    ok('stroke-dasharray' in a and 'de 3 puertas' in a, "el anillo dice cuántas de cuántas")
    ok('&lt;b&gt;' in e("<b>"), "lo que entra a la página va escapado")

    print("\nEl archivo por agente")
    sin_plugin = sorted({q for q in ORDEN if q != "La familia" and q not in PLUGIN_DE})
    ok(not sin_plugin, f"cada dueño sabe en qué plugin vive{' · falta ' + str(sin_plugin) if sin_plugin else ''}")
    ok(set(NO_CUBRE) == set(QUE_ES),
       "y cada plugin dice qué no cubre su corrida, que es la mitad del archivo")

    print("\nLa página con datos de mentira")
    demo = [{"grupo": "código", "cmd": PUERTAS[2][1], "porque": "prueba",
             "quien": "Vera", "etiqueta": "x.py", "ok": True, "ms": 12,
             "checks": 7, "fallas": 0}]
    salida = pagina(demo, True)
    ok(salida.startswith("<!doctype html>") and salida.endswith("</html>"),
       "la página es un documento completo")
    ok("Lo que esta corrida no cubre" in salida,
       "y lleva siempre lo que todavía no se sabe")
    md = pagina_md(demo, True)
    ok(md.startswith("# ") and "Lo que esta corrida no cubre" in md,
       "y la versión en markdown, que es la que GitHub sí muestra")
    ok("<code>" not in md and "<b>" not in md,
       "sin etiquetas de HTML sueltas en el markdown")
    ok("{comandos}" not in salida, "y ningún hueco del texto se quedó sin rellenar")
    ok(etiqueta(["py", str(RAIZ / "plugins/criterio-project/scripts/portafolio.py"), "selftest"])
       == "criterio-project/portafolio.py selftest",
       "la copia de Samuel no se confunde con la fuente de Vera")

    print(f"\n{'todo en verde' if not fallas else f'{len(fallas)} FALLAS'}")
    return 0 if not fallas else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Dibuja los resultados de la verificación.")
    ap.add_argument("--rapido", action="store_true",
                    help="no regenera el material sintético")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()

    print("\nCriterio · corriendo la verificación para dibujarla\n")
    filas = correr(args.rapido)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(pagina(filas, args.rapido), encoding="utf-8")
    SALIDA_MD.write_text(pagina_md(filas, args.rapido), encoding="utf-8")
    escritos = [SALIDA_MD] + por_agente(filas, args.rapido)
    rojas = [f for f in filas if not f["ok"]]
    print(f"\n{SALIDA.relative_to(RAIZ)} · {sum(f['checks'] for f in filas)} "
          f"comprobaciones en {len(filas)} puertas")
    for e in escritos:
        print(f"{e.relative_to(RAIZ)}")
    if rojas:
        print(f"{len(rojas)} en rojo, y la página lo dice")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
