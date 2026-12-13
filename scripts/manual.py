#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El manual de los comandos de la familia, escrito desde lo que ya los define.

    python3 scripts/manual.py           escribe docs/manual.es.md y docs/manual.md
    python3 scripts/manual.py --check   no escribe; falla si el manual se separó

**El manual no tiene texto propio.** Cada comando ya tiene dueño para cada cosa que el
manual dice de él: qué hace, en la tabla del README de su plugin (una en español y otra
en inglés); qué recibe, qué lee, qué muestra y qué escribe, en el `contratos.json` del
plugin, que `tests/contratos.py` compara contra cada corrida. Un manual escrito a mano
sería una tercera versión de las mismas frases, y el día que un comando cambie quedaría
diciendo lo de antes. Este se regenera, y `--check` rompe la verificación si alguien lo
editó o si un comando cambió sin regenerarlo.

El orden es el de la PMO, el mismo de cada ronda de pruebas —Alba define el producto,
Samuel ejecuta un proyecto, Vera consolida el portafolio—, después la CFO y la CLO, y al
final Rostrum, que publica lo de todas. Dentro de cada agente, el orden de la tabla de su
README.

El contrato está en español. El manual en inglés trae lo que tiene dueño en inglés —qué
hace cada comando y con qué skills— y remite al manual en español para el contrato
completo, en vez de traducirlo aquí y crear una segunda versión sin dueño.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"

AGENTES = [
    ("criterio-product", {"es": ("Alba", "un producto"), "en": ("Alba", "a product")}),
    ("criterio-project", {"es": ("Samuel", "un proyecto"), "en": ("Samuel", "a project")}),
    ("criterio-portfolio", {"es": ("Vera", "el portafolio"), "en": ("Vera", "the portfolio")}),
    ("criterio-finance", {"es": ("Clara", "el cierre"), "en": ("Clara", "the close")}),
    ("criterio-budget", {"es": ("Tomás", "el presupuesto"), "en": ("Tomás", "the budget")}),
    ("criterio-treasury", {"es": ("Áurea", "la tesorería"), "en": ("Áurea", "treasury")}),
    ("criterio-legal", {"es": ("Fidel", "los contratos"), "en": ("Fidel", "the contracts")}),
    ("criterio-compliance", {"es": ("Constanza", "el cumplimiento"), "en": ("Constanza", "compliance")}),
    ("criterio-sales", {"es": ("Augusto", "el pronóstico"), "en": ("Augusto", "the forecast")}),
    ("criterio-revenue", {"es": ("Valeria", "de la venta a la factura"), "en": ("Valeria", "from sale to invoice")}),
    ("criterio-security", {"es": ("Alexis", "el gobierno y los controles"), "en": ("Alexis", "governance and controls")}),
    ("criterio-vulnerability", {"es": ("Guillermo", "las vulnerabilidades"), "en": ("Guillermo", "vulnerabilities")}),
    ("criterio-resilience", {"es": ("Amparo", "la respuesta y la recuperación"), "en": ("Amparo", "response and recovery")}),
    ("criterio-assistant", {"es": ("Ofelia", "la oficina de dirección"), "en": ("Ofelia", "the executive office")}),
    ("criterio-server", {"es": ("Rostrum", "el portal de todas las familias"), "en": ("Rostrum", "the portal for every family")}),
]

FILA = re.compile(r"^\| `/(criterio-[a-z]+(?:-[a-z]+)*):([a-z-]+)` \| (.+?) \|\s*$")

TXT = {
    "es": {
        "titulo": "# Manual de los comandos de Criterio",
        "intro": ("Los {n} comandos de las familias PMO, CFO, CLO, CCO, CISO y EA y de Rostrum. Primero la PMO, en el orden "
                  "en que la usa: Alba define el producto, Samuel ejecuta un proyecto y Vera consolida el portafolio; "
                  "después la CFO —Clara cierra los libros, Tomás lleva el presupuesto y Áurea la tesorería—, "
                  "la CLO —Fidel lleva los contratos y Constanza el cumplimiento—, la CCO —Augusto el pronóstico y "
                  "Valeria de la venta a la factura—, la CISO —Alexis el gobierno y los controles, Guillermo las "
                  "vulnerabilidades y Amparo la respuesta y la recuperación— y la EA —Ofelia prepara la "
                  "oficina del ejecutivo—; y al final Rostrum, que publica lo de "
                  "todas. Cada comando se escribe con el prefijo de su plugin; el autocompletado hace el "
                  "resto.\n\n"
                  "Este manual se genera con `scripts/manual.py` desde la tabla del README de cada "
                  "plugin y su `contratos.json`, el mismo contrato que las pruebas comparan contra "
                  "cada corrida. No se edita a mano."),
        "agente": "## {nombre} · {que}",
        "hace": "**Qué hace.** {}",
        "arg": "**Argumento.** {}",
        "lee": "**Procesa.** {}",
        "muestra": "**Muestra.** {}",
        "escribe": "**Escribe.** {}",
        "nada": "nada: no escribe",
        "skills": "**Skills.** {}",
    },
    "en": {
        "titulo": "# Criterio command manual",
        "intro": ("The {n} commands of the PMO, CFO, CLO, CCO, CISO and EA families and Rostrum. First the PMO, in the order "
                  "it uses them: Alba defines the product, Samuel runs a project and Vera consolidates the portfolio; "
                  "then the CFO family —Clara closes the books, Tomás runs the budget and Áurea treasury—, the "
                  "CLO family —Fidel handles the contracts and Constanza compliance—, the CCO family —Augusto the "
                  "forecast and Valeria from sale to invoice—, the CISO family —Alexis governance and controls, "
                  "Guillermo vulnerabilities and Amparo response and recovery— and the EA family —Ofelia "
                  "prepares the executive's office—; and at the end Rostrum, which "
                  "publishes all of them. Each command is typed with its plugin prefix; autocomplete does the "
                  "rest.\n\n"
                  "This manual is generated by `scripts/manual.py` from each plugin's README table "
                  "and its `contratos.json`, the same contract the tests check against every run; "
                  "the contract's texts come in English from `docs/manual.en.json`. Do not edit by hand."),
        "agente": "## {nombre} · {que}",
        "hace": "**What it does.** {}",
        "arg": "**Argument.** {}",
        "lee": "**Processes.** {}",
        "muestra": "**Shows.** {}",
        "escribe": "**Writes.** {}",
        "nada": "nothing: it writes nothing",
        "skills": "**Skills.** {}",
    },
}


def tabla(plugin: str, idioma: str) -> list[tuple[str, str]]:
    readme = RAIZ / "plugins" / plugin / ("README.es.md" if idioma == "es" else "README.md")
    filas = []
    for linea in readme.read_text(encoding="utf-8").splitlines():
        m = FILA.match(linea)
        if m and m.group(1) == plugin:
            filas.append((m.group(2), m.group(3).strip()))
    return filas


def lista(xs) -> str:
    """Una ruta va como código —`<estado>` sin comillas se lo come el Markdown como etiqueta—;
    lo demás, como texto."""
    xs = [x for x in (xs or []) if x]
    return "; ".join(f"`{x}`" if ("<" in x or "/" in x) and "`" not in x else seguro(x) for x in xs)


def seguro(x: str) -> str:
    """Fuera del código, un `<` se escapa por la misma razón."""
    partes = x.split("`")
    return "`".join(p if i % 2 else p.replace("<", "&lt;") for i, p in enumerate(partes))


# El contrato está en español; el manual en inglés toma cada texto suyo de docs/manual.en.json, y
# --check falla si uno no tiene traducción. Una ruta pura no se traduce.
EN = json.loads((RAIZ / "docs" / "manual.en.json").read_text(encoding="utf-8"))["textos"]
RUTA = re.compile(r"[<>\w./\-*{}]+")


def construir(idioma: str) -> tuple[str, list[str]]:
    t, faltan, partes, n = TXT[idioma], [], [], 0

    def tr(x: str) -> str:
        if idioma == "es" or RUTA.fullmatch(x):
            return x
        if x not in EN:
            faltan.append(f"docs/manual.en.json no traduce «{x}»")
            return x
        return EN[x]
    for plugin, nombres in AGENTES:
        contratos = json.loads((RAIZ / "plugins" / plugin / "contratos.json").read_text(encoding="utf-8"))["comandos"]
        filas = tabla(plugin, idioma)
        vistos = {c for c, _ in filas}
        for c in sorted(set(contratos) - vistos):
            faltan.append(f"{plugin}:{c} no está en la tabla del README ({idioma})")
        for c in sorted(vistos - set(contratos)):
            faltan.append(f"{plugin}:{c} está en el README ({idioma}) y no tiene contrato")
        nombre, que = nombres[idioma]
        partes.append(t["agente"].format(nombre=nombre, que=que))
        for comando, hace in filas:
            k = contratos.get(comando)
            if k is None:
                continue
            n += 1
            bloque = [f"### `/{plugin}:{comando}`", t["hace"].format(seguro(hace))]
            ent, sal = k.get("entrada") or {}, k.get("salida") or {}
            if ent.get("argumento"):
                bloque.append(t["arg"].format(f"`{tr(ent['argumento'])}`"))
            if ent.get("lee"):
                bloque.append(t["lee"].format(lista([tr(x) for x in ent["lee"]])))
            if sal.get("muestra"):
                bloque.append(t["muestra"].format(seguro(tr(sal["muestra"]))))
            bloque.append(t["escribe"].format(lista([tr(x) for x in sal.get("escribe") or []]) or t["nada"]))
            sk = (k.get("reglas") or {}).get("skills") or []
            if sk:
                bloque.append(t["skills"].format(", ".join(f"**{s}**" for s in sk)))
            partes.append("\n\n".join(bloque))
    texto = "\n\n".join([t["titulo"], t["intro"].format(n=n), *partes]) + "\n"
    return texto, faltan


def main() -> int:
    ap = argparse.ArgumentParser(description="El manual de los comandos, desde el README y el contrato.")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    malos = []
    for idioma, archivo in (("es", DOCS / "manual.es.md"), ("en", DOCS / "manual.md")):
        texto, faltan = construir(idioma)
        malos += faltan
        if a.check:
            if not archivo.is_file() or archivo.read_text(encoding="utf-8") != texto:
                malos.append(f"{archivo.relative_to(RAIZ)} no es el que sale de los README y los contratos: "
                             "corre python3 scripts/manual.py")
        else:
            archivo.write_text(texto, encoding="utf-8")
            print(f"  escrito {archivo.relative_to(RAIZ)} · {texto.count('### ')} comandos")
    for m in malos:
        print("  FALLA", m)
    if not malos and a.check:
        print("  OK    el manual dice lo que dicen los README y los contratos")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
