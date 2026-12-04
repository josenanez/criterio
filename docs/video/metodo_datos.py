#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Los datos del video «Un agente no es un prompt» (src/metodo.jsx), desde el repositorio.

    python3 docs/video/metodo_datos.py           escribe docs/video/src/metodo.json
    python3 docs/video/metodo_datos.py --check   no escribe; falla si el archivo se separó

El video cuenta el método con un ejemplo, la CTO. Lo que el portal ya publica —los agentes, sus
señales y comandos, las fuentes, los países y las industrias— lo toma el video de src/lib, como los
demás. Aquí está solo lo que el portal no publica: la evolución del piso de la familia del ejemplo,
ronda por ronda, y los días que tardó; las skills de cada agente; los defectos por origen; el costo
de una consulta y del reloj sin pendientes. Nada se escribe a mano: se regenera con cada versión.
"""
from __future__ import annotations

import datetime as dt
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "docs" / "video" / "src" / "metodo.json"
EJEMPLO = "cto"
# El reloj de un día sin pendientes antes del camino corto: la medida del commit 00cb4130 (15 de
# noviembre de 2026), que consumo-pruebas.json no guarda porque es anterior a la ronda que mide.
RELOJ_ANTES = 300_000
ORDEN = ["pmo", "ea", "cfo", "clo", "cco", "ciso", "chro", "cae", "cdo", "cro", "cmo", "cto"]


def leer(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def recorte(ruta: str, desde: str, n: int) -> list[str]:
    """Las n líneas de un archivo del repositorio desde la que contiene `desde`, sin la sangría común."""
    lineas = (RAIZ / ruta).read_text(encoding="utf-8").splitlines()
    i = next(k for k, x in enumerate(lineas) if desde in x)
    trozo = lineas[i:i + n]
    sangria = min(len(x) - len(x.lstrip()) for x in trozo if x.strip())
    return [x[sangria:] for x in trozo]


def proceso() -> dict:
    """Lo que se ve en pantalla de cada paso: recortes de los archivos reales del ejemplo."""
    fam = leer(RAIZ / "families" / f"criterio-{EJEMPLO}" / "familia.json")
    a = fam["agentes"][0]
    fuente = leer(RAIZ / "families" / f"criterio-{EJEMPLO}" / "fuentes.json")["secciones"][0]["fuentes"][0]
    decision = next((RAIZ / "docs" / "decisions").glob("0037-*.md"))
    skill = next((RAIZ / "plugins" / a["plugin"] / "skills").glob("*-intake/SKILL.md"))
    sk = skill.read_text(encoding="utf-8").splitlines()
    contratos = leer(RAIZ / "plugins" / a["plugin"] / "contratos.json")["comandos"]
    barrido = next(k for k in contratos if k.endswith("-scan"))
    material = sorted(p.parent for p in (RAIZ / "tests" / f"criterio-{EJEMPLO}" / "material").glob("*/clave.json"))
    clave = leer(material[0] / "clave.json")
    verif = (RAIZ / "scripts" / "verificar.py").read_text(encoding="utf-8")
    puertas = verif[verif.index("PUERTAS = ["):].split("\n]")[0].count('\n    ("')
    ultima = leer(RAIZ / "registro" / "versiones.json")["versiones"][-1]
    motor = next(p for p in (RAIZ / "plugins" / a["plugin"] / "scripts").glob("*.py")
                 if '"change_without_approval"' in p.read_text(encoding="utf-8") and "alerta(" in p.read_text(encoding="utf-8"))
    return {
        "decision": {"ruta": str(decision.relative_to(RAIZ)), "titulo": decision.read_text(encoding="utf-8").splitlines()[0].lstrip("# "),
                     "secciones": [x for x in decision.read_text(encoding="utf-8").splitlines() if x.startswith("## ")][:4]},
        "familia": {"ruta": f"families/criterio-{EJEMPLO}/familia.json", "agente": a["id"], "nombre": a["nombre"], "rol": a["rol"],
                    "nunca": a["nunca"], "senal": {"id": a["senales"][0]["id"], "es": a["senales"][0]["es"], "en": a["senales"][0]["en"]}},
        "fuente": {"ruta": f"families/criterio-{EJEMPLO}/fuentes.json", "id": fuente["id"], "fuente": fuente["fuente"],
                   "consultada": fuente["consultada"], "estado": fuente["estado"]},
        "skill": {"ruta": str(skill.relative_to(RAIZ)), "lineas": [x for x in sk[:3] if x != "---"][:2]},
        "motor": {"ruta": str(motor.relative_to(RAIZ)),
                  "lineas": recorte(str(motor.relative_to(RAIZ)), "if not emerg and not estd and (not apr or apr > impl):", 4)},
        "contrato": {"ruta": f"plugins/{a['plugin']}/contratos.json", "comando": barrido,
                     "argumento": contratos[barrido]["entrada"]["argumento"], "escribe": contratos[barrido]["salida"]["escribe"]},
        "rastro": {"ruta": f"plugins/{a['plugin']}/scripts/rastro.py",
                   "lineas": recorte(f"plugins/{a['plugin']}/scripts/rastro.py", "<fecha>-<comando>-<n>.md", 3)},
        "material": {"ruta": f"tests/criterio-{EJEMPLO}/material", "entidades": [p.name for p in material],
                     "clave": clave["entidad"], "esperado": clave["esperado"][:3]},
        "ronda": {"ruta": "tests/ronda_familia.py", "lineas": recorte("tests/ronda_familia.py", "ronda_familia.py armar", 4)},
        "puertas": {"ruta": "scripts/verificar.py", "total": puertas},
        "liberar": {"ruta": "registro/versiones.json", "version": ultima["version"], "fecha": ultima["fecha"],
                    "huella": (ultima.get("sha256") or "")[:16]},
    }


def datos() -> dict:
    versiones = leer(RAIZ / "registro" / "versiones.json")["versiones"]
    # El piso del ejemplo cada vez que sumó rondas, y los días de su primera versión a la última.
    pisos, vistas, fechas = [], set(), []
    for v in versiones:
        f = (v.get("familias") or {}).get(EJEMPLO)
        if f:
            fechas.append(v["fecha"])
        c = (v.get("calidad") or {}).get(EJEMPLO) or {}
        if c.get("pisos") and len(c.get("rondas") or []) not in vistas:
            vistas.add(len(c["rondas"]))
            p = c["pisos"]
            pisos.append({"rondas": len(c["rondas"]), "senales": p["Señales · cobertura"], "datos": p["Datos extraídos"]})
    dias = (dt.date.fromisoformat(fechas[-1]) - dt.date.fromisoformat(fechas[0])).days

    filas, agentes = [], {}
    for s in ORDEN:
        fam = leer(RAIZ / "families" / f"criterio-{s}" / "familia.json")
        for a in fam["agentes"]:
            sk = sorted(p.parent.name for p in (RAIZ / "plugins" / a["plugin"] / "skills").glob("*/SKILL.md"))
            agentes[a["id"]] = {"rol": s, "skills": sk}
            filas += [[s, a["id"], k] for k in sk]
    usos = Counter(k for _, _, k in filas)

    defectos = Counter()
    for f in (RAIZ / "tests" / "evidencias").rglob("defectos.json"):
        d = leer(f)
        for x in (d.get("defectos", []) if isinstance(d, dict) else d):
            if isinstance(x, dict):
                defectos[x.get("origen", "otro")] += 1

    cons = leer(RAIZ / "plugins" / "criterio-server" / "scripts" / "consumo-pruebas.json")["agentes"]
    cmds = [x for v in cons.values() for x in v.get("comandos", {}).values()]
    sin = [v["indicador"]["sin_pendientes"]["tokens"] for v in cons.values()
           if (v.get("indicador") or {}).get("sin_pendientes")]
    return {
        "proceso": proceso(),
        "nota": "Generado por docs/video/metodo_datos.py desde el repositorio; no se edita a mano.",
        "ejemplo": {"sigla": EJEMPLO, "pisos": pisos, "dias": dias,
                    "skills": {a: v["skills"] for a, v in agentes.items() if v["rol"] == EJEMPLO}},
        "red": {"filas": filas, "agentes": len(agentes), "skills": len(usos),
                "compartidas": sum(1 for n in usos.values() if n > 1), "roles": len(ORDEN)},
        "defectos": {"total": sum(defectos.values()), "agente": defectos.get("agente", 0)},
        "costo": {"consulta_usd": round(statistics.median(x["mediana_costo_usd"] for x in cmds if x.get("mediana_costo_usd") is not None), 2),
                  "consulta_s": round(statistics.median(x["mediana_segundos"] for x in cmds if x.get("mediana_segundos"))),
                  "reloj_antes": RELOJ_ANTES, "reloj_ahora": round(statistics.median(sin))},
    }


def main() -> int:
    texto = json.dumps(datos(), ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        ok = SALIDA.exists() and SALIDA.read_text(encoding="utf-8") == texto
        print("metodo.json coincide con el repositorio" if ok else "metodo.json se separó: corre docs/video/metodo_datos.py")
        return 0 if ok else 1
    SALIDA.write_text(texto, encoding="utf-8")
    print(f"{SALIDA.relative_to(RAIZ)} escrito")
    return 0


if __name__ == "__main__":
    sys.exit(main())
