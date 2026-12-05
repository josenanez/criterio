#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El informe en inglés: cada texto que escribe un motor tiene su traducción, y en inglés el motor
levanta exactamente lo mismo que en español.

    python3 tests/idioma.py              las dos cosas
    python3 tests/idioma.py --catalogos  solo los catálogos (rápido)

**Los catálogos.** Cada texto para personas de un motor pasa por `tx("plantilla en español", …)`.
La traducción vive al lado del motor, en `<motor>.en.json`, y viaja con él a cada plugin que lo
copia (scripts/sincronizar.py). Aquí se exige que cada plantilla del código tenga su traducción, que
la traducción no use un marcador que la plantilla no tiene, y que el catálogo no guarde plantillas
que el código ya no usa.

**La equivalencia.** Las once evaluaciones del material corren con CRITERIO_IDIOMA=en y tienen que
salir iguales que en español: las mismas señales, con la misma clave. La clave de una alerta sale
siempre del texto en español, así que una corrida en inglés se califica contra la misma clave.
Si un motor decide algo por el texto que muestra, aquí se ve: en inglés ese texto cambia.
"""
from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MARCA = re.compile(r"(?<!\{)\{(\d+)([^{}]*)\}(?!\})")
EVALUACIONES = ["cfo", "clo", "cco", "ciso", "chro", "cae", "cdo", "cro", "cmo", "cto", "ea"]


# Los motores que se editan (la fuente que scripts/sincronizar.py copia a los demás plugins). Un motor
# nuevo que escribe textos para personas entra aquí con su catálogo.
FUENTES = ["criterio-finance/scripts/nucleo.py", "criterio-finance/scripts/finanzas.py", "criterio-legal/scripts/legal.py",
           "criterio-sales/scripts/ventas.py", "criterio-security/scripts/seguridad.py", "criterio-roles/scripts/talento.py",
           "criterio-audit-plan/scripts/auditoria.py", "criterio-data-governance/scripts/datos.py",
           "criterio-risk-appetite/scripts/riesgos.py", "criterio-claims/scripts/mercadeo.py",
           "criterio-changes/scripts/tecnologia.py", "criterio-assistant/scripts/asistente.py",
           "criterio-portfolio/scripts/portafolio.py", "criterio-portfolio/scripts/informe.py",
           "criterio-product/scripts/producto.py"]


def fuentes() -> list[Path]:
    return [RAIZ / "plugins" / f for f in FUENTES]


def plantillas(src: str) -> set[str]:
    return {n.args[0].value for n in ast.walk(ast.parse(src))
            if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "tx" and n.args
            and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)}


def catalogos() -> list[str]:
    problemas = []
    for p in fuentes():
        cat = p.with_name(p.stem + ".en.json")
        if not cat.exists():
            problemas.append(f"{p.relative_to(RAIZ)}: falta {cat.name}")
            continue
        m = json.loads(cat.read_text(encoding="utf-8")).get("mensajes") or {}
        codigo = plantillas(p.read_text(encoding="utf-8"))
        for k in sorted(codigo - set(m)):
            problemas.append(f"{p.name}: sin traducción {k!r}")
        for k in sorted(set(m) - codigo):
            problemas.append(f"{cat.name}: sobra {k!r}, el código ya no la usa")
        for k, v in m.items():
            if not v.strip() or not set(MARCA.findall(v)) <= set(MARCA.findall(k)):
                problemas.append(f"{cat.name}: {k!r} → {v!r} usa un marcador que la plantilla no tiene")
        print(f"  {'ok  ' if not problemas else '    '} {p.relative_to(RAIZ)}: {len(codigo)} textos, {len(m)} traducciones")
    return problemas


def equivalencia() -> list[str]:
    problemas = []
    for f in EVALUACIONES:
        ev = RAIZ / "tests" / f"criterio-{f}" / "evaluar.py"
        r = subprocess.run([sys.executable, str(ev)], capture_output=True, text=True,
                           env={**os.environ, "CRITERIO_IDIOMA": "en"}, timeout=900)
        ultima = (r.stdout.strip().splitlines() or ["(sin salida)"])[-1]
        bien = r.returncode == 0 and ultima.strip() == "OK"
        print(f"  {'ok  ' if bien else 'FALLA'} {f}: en inglés, {ultima.strip()}")
        if not bien:
            problemas.append(f"{f}: en inglés la evaluación no sale igual ({ultima.strip()})" + (f"\n{r.stderr[-600:]}" if r.stderr else ""))
    return problemas


def main() -> int:
    problemas = catalogos()
    if "--catalogos" not in sys.argv:
        problemas += equivalencia()
    for x in problemas:
        print("  ✗", x)
    print("OK" if not problemas else f"{len(problemas)} problemas")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
