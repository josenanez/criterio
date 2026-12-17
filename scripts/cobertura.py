#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La cobertura, en cada prueba (decisión 0040): la pirámide de países e industrias de cada familia, y la regla.

    python3 scripts/cobertura.py            escribe la sección en el DISENO de cada familia y tests/evidencias/cobertura.json
    python3 scripts/cobertura.py --check    falla si una sección no está al día o si una ronda no abrió ninguna celda
    python3 scripts/cobertura.py --siguiente <familia>   las celdas que tiene que abrir la próxima prueba de la familia

La pirámide sale de la evidencia: cada ronda publicada (su entidad del material dice el país y la industria) y
cada paquete real probado (tests/evidencias/reales/resumen.json). Una celda es un país o una industria de una
familia. **La regla:** desde la ronda que dice `desde_ronda` en families/<familia>/cobertura.json, cada ronda de
la familia abre al menos una celda nueva —un país o una industria que ninguno de sus agentes había probado—, en
el orden de la pirámide: primero lo que menos familias tienen. Una ronda que no abre ninguna (una verificación,
una corrección) lleva su justificación escrita en el mismo archivo, o la puerta falla. Así la brecha se cierra en
cada prueba, y no como una tarea aparte.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import paises_probados as PP  # noqa: E402

PAISES = list(PP.PAISES)
INDUSTRIAS = ["banca", "cooperativas", "seguros", "publica", "retail", "manufactura", "mineria", "oil-gas", "energia",
              "construccion", "logistica", "telecomunicaciones", "tecnologia", "salud", "servicios"]
NOMBRE_IND = {"es": {"banca": "banca", "cooperativas": "cooperativas", "seguros": "seguros", "publica": "sector público", "retail": "retail",
                     "manufactura": "manufactura", "mineria": "minería", "oil-gas": "oil & gas", "energia": "energía",
                     "construccion": "construcción", "logistica": "logística", "telecomunicaciones": "telecomunicaciones",
                     "tecnologia": "tecnología", "salud": "salud", "servicios": "servicios"},
              "en": {"banca": "banking", "cooperativas": "credit unions", "seguros": "insurance", "publica": "public sector", "retail": "retail",
                     "manufactura": "manufacturing", "mineria": "mining", "oil-gas": "oil & gas", "energia": "energy",
                     "construccion": "construction", "logistica": "logistics", "telecomunicaciones": "telecommunications",
                     "tecnologia": "technology", "salud": "health", "servicios": "services"}}
INICIO = "<!-- cobertura · generado por scripts/cobertura.py desde la evidencia (decisión 0040); no se edita a mano -->"
FIN = "<!-- /cobertura -->"
SIGLAS = [d.name.replace("criterio-", "") for d in sorted((RAIZ / "families").iterdir()) if d.is_dir() and d.name != "criterio-pmo"]


def industria(t: str | None) -> str | None:
    t = unicodedata.normalize("NFD", str(t or "").lower()).encode("ascii", "ignore").decode().strip()
    t = {"cooperativa": "cooperativas", "oil & gas": "oil-gas", "oil-&-gas": "oil-gas", "sector publico": "publica", "bc": "banca",
         "consumo": "retail"}.get(t, t.replace(" ", "-"))
    return t if t in INDUSTRIAS else None


def pruebas(sigla: str) -> list[dict]:
    """Cada prueba de la familia en orden: ronda (las reales van con su número de paquete), agentes, país, industria."""
    out = [{"ronda": x["ronda"], "carpeta": x["carpeta"], "agentes": sorted(x["agentes"]), "pais": x["pais"],
            "industria": industria(x["industria"])} for x in PP.corridas(sigla)]
    reales = RAIZ / "tests" / "evidencias" / "reales" / "resumen.json"
    if reales.is_file():
        for r in json.loads(reales.read_text(encoding="utf-8")):
            if r["familia"] == sigla:
                out.append({"ronda": None, "carpeta": r["paquete"], "agentes": ["*"], "pais": r["pais"], "industria": industria(r["industria"])})
    return out


def piramide() -> dict:
    fam = {}
    for s in SIGLAS:
        ps = pruebas(s)
        fam[s] = {"paises": sorted({p["pais"] for p in ps if p["pais"]}, key=PAISES.index),
                  "industrias": sorted({p["industria"] for p in ps if p["industria"]}, key=INDUSTRIAS.index)}
    por_pais = {c: sum(c in f["paises"] for f in fam.values()) for c in PAISES}
    por_ind = {i: sum(i in f["industrias"] for f in fam.values()) for i in INDUSTRIAS}
    for s, f in fam.items():
        # Lo que falta, primero lo que menos familias tienen (a igualdad, el orden del registro de países).
        f["faltan_paises"] = sorted((c for c in PAISES if c not in f["paises"]), key=lambda c: (por_pais[c], PAISES.index(c)))
        f["faltan_industrias"] = sorted((i for i in INDUSTRIAS if i not in f["industrias"]), key=lambda i: (por_ind[i], INDUSTRIAS.index(i)))
    return {"familias": fam, "por_pais": por_pais, "por_industria": por_ind, "total_familias": len(SIGLAS)}


def siguiente(p: dict, sigla: str, n: int = 3) -> list[tuple[str | None, str | None]]:
    """Las próximas celdas: un país que falta con una industria que falta; cuando ya no falta uno, el que menos tiene."""
    f = p["familias"][sigla]
    paises = f["faltan_paises"] or sorted(PAISES, key=lambda c: p["por_pais"][c])
    inds = f["faltan_industrias"] or sorted(INDUSTRIAS, key=lambda i: p["por_industria"][i])
    return [(paises[k % len(paises)], inds[k % len(inds)]) for k in range(n)]


def config(sigla: str) -> dict:
    ruta = RAIZ / "families" / f"criterio-{sigla}" / "cobertura.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else {}


def reglas(sigla: str) -> list[str]:
    """Cada ronda desde `desde_ronda` abre una celda para alguno de sus agentes, o trae su justificación."""
    cfg = config(sigla)
    if "desde_ronda" not in cfg:
        return [f"{sigla}: falta families/criterio-{sigla}/cobertura.json con desde_ronda"]
    vistos: dict[str, set] = {}
    rondas: dict[int, list] = {}
    for x in sorted((x for x in pruebas(sigla) if x["ronda"] is not None), key=lambda x: x["ronda"]):
        rondas.setdefault(x["ronda"], []).append(x)
    malas = []
    for r, xs in sorted(rondas.items()):
        abre = False
        for x in xs:
            for a in x["agentes"]:
                v = vistos.setdefault(a, set())
                if ("p", x["pais"]) not in v or ("i", x["industria"]) not in v:
                    abre = True
        for x in xs:
            for a in x["agentes"]:
                vistos[a] |= {("p", x["pais"]), ("i", x["industria"])}
        if r > cfg["desde_ronda"] and not abre and str(r) not in (cfg.get("justificaciones") or {}):
            malas.append(f"{sigla}: la ronda {r} no abrió ningún país ni industria y no trae justificación en cobertura.json")
    return malas


def seccion(p: dict, sigla: str, idioma: str) -> str:
    f, n = p["familias"][sigla], p["total_familias"]
    ind = NOMBRE_IND[idioma]
    nom = lambda c: PP.PAISES[c]["nombre"][idioma]  # noqa: E731
    sig = siguiente(p, sigla)
    if idioma == "es":
        l = [INICIO, "## La cobertura, en cada prueba", "",
             "Cada prueba de esta familia abre al menos un país o una industria que sus agentes no habían probado, en el orden de la "
             "pirámide de todas las familias: primero lo que menos familias tienen ([decisión 0040](../../docs/decisions/0040-la-cobertura-en-cada-prueba.md)). "
             "Una ronda que no abre nada —una verificación, una corrección— lleva su justificación en `cobertura.json`, o la verificación falla.", "",
             f"- **Países probados:** {len(f['paises'])} de {len(PAISES)}: {', '.join(nom(c) for c in f['paises']) or '—'}.",
             f"- **Industrias probadas:** {len(f['industrias'])} de {len(INDUSTRIAS)}: {', '.join(ind[i] for i in f['industrias']) or '—'}.",
             f"- **Faltan, en el orden de la pirámide:** {', '.join(f'{nom(c)} ({p["por_pais"][c]} de {n} familias)' for c in f['faltan_paises']) or 'ningún país'}; "
             f"{', '.join(f'{ind[i]} ({p["por_industria"][i]} de {n})' for i in f['faltan_industrias']) or 'ninguna industria'}.",
             f"- **La próxima prueba lleva al menos una de estas celdas:** {'; '.join(f'{nom(c)} · {ind[i]}' for c, i in sig)}.", "", FIN]
    else:
        l = [INICIO, "## Coverage, in every test", "",
             "Every test of this family opens at least one country or industry its agents had not tested, in the order of the pyramid "
             "across all families: what the fewest families have comes first ([decision 0040](../../docs/decisions/0040-la-cobertura-en-cada-prueba.md)). "
             "A round that opens nothing —a verification, a fix— carries its justification in `cobertura.json`, or verification fails.", "",
             f"- **Countries tested:** {len(f['paises'])} of {len(PAISES)}: {', '.join(nom(c) for c in f['paises']) or '—'}.",
             f"- **Industries tested:** {len(f['industrias'])} of {len(INDUSTRIAS)}: {', '.join(ind[i] for i in f['industrias']) or '—'}.",
             f"- **Missing, in pyramid order:** {', '.join(f'{nom(c)} ({p["por_pais"][c]} of {n} families)' for c in f['faltan_paises']) or 'no country'}; "
             f"{', '.join(f'{ind[i]} ({p["por_industria"][i]} of {n})' for i in f['faltan_industrias']) or 'no industry'}.",
             f"- **The next test includes at least one of these cells:** {'; '.join(f'{nom(c)} · {ind[i]}' for c, i in sig)}.", "", FIN]
    return "\n".join(l)


def escribir(check: bool) -> int:
    p = piramide()
    fallas = []
    salida = RAIZ / "tests" / "evidencias" / "cobertura.json"
    datos = json.dumps(p, ensure_ascii=False, indent=1) + "\n"
    if check:
        if not salida.is_file() or salida.read_text(encoding="utf-8") != datos:
            fallas.append("tests/evidencias/cobertura.json no está al día")
    else:
        salida.write_text(datos, encoding="utf-8")
    for s in SIGLAS:
        for nombre, idioma in (("DISENO.es.md", "es"), ("DISENO.md", "en")):
            ruta = RAIZ / "families" / f"criterio-{s}" / nombre
            if not ruta.is_file():
                continue
            t = ruta.read_text(encoding="utf-8")
            sec = seccion(p, s, idioma)
            nuevo = (t[:t.index(INICIO)] + sec + t[t.index(FIN) + len(FIN):]) if INICIO in t and FIN in t else t.rstrip("\n") + "\n\n" + sec + "\n"
            if nuevo != t:
                if check:
                    fallas.append(f"{ruta.relative_to(RAIZ)}: la sección de cobertura no está al día")
                else:
                    ruta.write_text(nuevo, encoding="utf-8")
        fallas += reglas(s)
    for x in fallas:
        print(f"  ✗ {x}")
    if not fallas:
        bajo = sorted(p["por_pais"].items(), key=lambda x: x[1])[:3]
        print(f"  la cobertura de {len(SIGLAS)} familias está al día; lo más bajo: "
              + ", ".join(f"{c} {v}/{p['total_familias']}" for c, v in bajo))
    return 1 if fallas else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--siguiente")
    a = ap.parse_args()
    if a.siguiente:
        p = piramide()
        for c, i in siguiente(p, a.siguiente.replace("criterio-", "")):
            print(f"{c} · {i}")
        return 0
    return escribir(a.check)


if __name__ == "__main__":
    sys.exit(main())
