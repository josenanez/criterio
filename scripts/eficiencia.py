#!/usr/bin/env python3
"""La eficiencia de cada familia, en cada cambio (decisión 0039).

    python3 scripts/eficiencia.py                        escribe la sección de cada DISENO.es.md y DISENO.md
    python3 scripts/eficiencia.py --check                falla si un comando cuesta más de 10 % sobre su línea
                                                         base sin una razón escrita, si una familia no tiene
                                                         eficiencia.json o si una sección no es la que sale
    python3 scripts/eficiencia.py --linea-base <familia> fija la línea base de esa familia con el consumo de hoy;
                                                         solo después de una palanca medida, nunca para tapar una subida

El consumo sale de plugins/criterio-server/scripts/consumo-pruebas.json, que escribe scripts/consumo_pruebas.py
desde las corridas publicadas. Cada familia guarda en families/criterio-<familia>/eficiencia.json su línea
base (la mediana de tokens por agente y comando, con su fecha), las palancas que se aplicaron con el antes y el
después, y las justificaciones de un comando que subió.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONSUMO = RAIZ / "plugins" / "criterio-server" / "scripts" / "consumo-pruebas.json"
TOLERANCIA = 0.10
INICIO = "<!-- eficiencia · generado por scripts/eficiencia.py desde eficiencia.json y el consumo medido; no se edita a mano -->"
FIN = "<!-- /eficiencia -->"

T = {
    "es": {
        "archivo": "DISENO.es.md", "titulo": "## La eficiencia, en cada cambio",
        "regla": ("Cada vez que se toca esta familia se mide su costo por comando contra la línea base, se ataca el comando "
                  "más caro y se anota la palanca con el antes y el después. La puerta `scripts/eficiencia.py --check` falla "
                  "si un comando cuesta más de 10 % sobre su línea base sin una razón escrita "
                  "([decisión 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md))."),
        "base": "Línea base del {f}: {t} tokens por entidad, la suma de la mediana de sus {n} comandos medidos; la instalación es el {s} %.",
        "sin": "Sin corridas publicadas todavía: la línea base se fija con la primera ronda.",
        "caros": "Lo más caro: {l}.",
        "palancas": "Palancas aplicadas:", "ninguna": "Ninguna palanca registrada desde la línea base.",
        "palanca": "- {fecha} · `{comando}`: {que} ({antes} → {despues} tokens)",
        "palanca_sin": "- {fecha} · `{comando}`: {que} (antes, {antes} tokens por comando, en mediana; el después se mide en la próxima ronda)",
        "mil": lambda v: f"{v / 1000:,.0f} mil".replace(",", "."), "millones": lambda v: f"{v / 1e6:,.2f} M".replace(".", ","),
    },
    "en": {
        "archivo": "DISENO.md", "titulo": "## Efficiency, on every change",
        "regla": ("Every time this family is touched, its cost per command is measured against the baseline, the most "
                  "expensive command is worked on and the lever is recorded with its before and after. The "
                  "`scripts/eficiencia.py --check` gate fails if a command costs more than 10 % over its baseline with no "
                  "written reason ([decision 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md))."),
        "base": "Baseline as of {f}: {t} tokens per entity, the sum of the median of its {n} measured commands; setup is {s} %.",
        "sin": "No published runs yet: the baseline is set with the first round.",
        "caros": "The most expensive: {l}.",
        "palancas": "Levers applied:", "ninguna": "No lever recorded since the baseline.",
        "palanca": "- {fecha} · `{comando}`: {que} ({antes} → {despues} tokens)",
        "palanca_sin": "- {fecha} · `{comando}`: {que} (before, {antes} tokens per command, median; the after is measured in the next round)",
        "mil": lambda v: f"{v / 1000:,.0f}k", "millones": lambda v: f"{v / 1e6:,.2f} M",
    },
}


def familias() -> list[Path]:
    return sorted(p for p in (RAIZ / "families").glob("criterio-*") if (p / "familia.json").is_file())


def consumo_de(sigla: str) -> dict[str, dict[str, int]]:
    """Por agente de la familia: la mediana de tokens de cada comando medido."""
    d = json.loads(CONSUMO.read_text(encoding="utf-8")).get("agentes") or {}
    return {a: {c: v["mediana"] for c, v in x["comandos"].items()} for a, x in sorted(d.items()) if x.get("familia") == sigla}


def _leer(fam: Path) -> dict | None:
    p = fam / "eficiencia.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def linea_base(fam: Path) -> None:
    sigla = fam.name.removeprefix("criterio-")
    ef = _leer(fam) or {"nota": "Línea base de costo, palancas y justificaciones de la familia (decisión 0039). La línea base la fija scripts/eficiencia.py --linea-base; lo demás se escribe a mano.",
                        "palancas": [], "justificaciones": {}}
    ef["fecha"] = dt.date.today().isoformat()
    ef["linea_base"] = consumo_de(sigla)
    (fam / "eficiencia.json").write_text(json.dumps(ef, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"  línea base de {sigla}: {sum(len(v) for v in ef['linea_base'].values())} comandos")


def seccion(fam: Path, i: str) -> str:
    t, ef = T[i], _leer(fam) or {}
    base = ef.get("linea_base") or {}
    cmds = [(m, c) for cs in base.values() for c, m in cs.items()]
    L = [INICIO, t["titulo"], "", t["regla"], ""]
    if not cmds:
        L.append(t["sin"])
    else:
        total = sum(m for m, _ in cmds)
        setup = sum(m for m, c in cmds if c.endswith("-setup"))
        L.append(t["base"].format(f=ef.get("fecha"), t=t["millones"](total), n=len(cmds), s=round(100 * setup / total) if total else 0))
        L.append("")
        L.append(t["caros"].format(l=" · ".join(f"`{c}` {t['mil'](m)}" for m, c in sorted(cmds, reverse=True)[:3])))
    L.append("")
    pal = ef.get("palancas") or []
    if pal:
        L.append(t["palancas"])
        L += [t["palanca" if p.get("despues") is not None else "palanca_sin"].format(
                  fecha=p["fecha"], comando=p["comando"], que=p["que"][i] if isinstance(p["que"], dict) else p["que"],
                  antes=p["antes"], despues=p.get("despues")) for p in pal]
    else:
        L.append(t["ninguna"])
    return "\n".join(L + [FIN])


def revisar() -> list[str]:
    malos = []
    for fam in familias():
        sigla = fam.name.removeprefix("criterio-")
        ef = _leer(fam)
        if ef is None:
            malos.append(f"{fam.name}: no tiene eficiencia.json (decisión 0039)")
            continue
        hoy, base, just = consumo_de(sigla), ef.get("linea_base") or {}, ef.get("justificaciones") or {}
        for a, cs in hoy.items():
            for c, m in cs.items():
                b = (base.get(a) or {}).get(c)
                if b and m > b * (1 + TOLERANCIA) and not just.get(c):
                    malos.append(f"{fam.name} · {a} · {c}: {m} tokens contra {b} de su línea base (+{round(100 * (m / b - 1))} %) y sin razón escrita")
    return malos


def escribir(check: bool) -> int:
    malos = revisar() if check else []
    for fam in familias():
        for i in ("es", "en"):
            p = fam / T[i]["archivo"]
            if not p.is_file():
                continue
            s = p.read_text(encoding="utf-8")
            sec = seccion(fam, i)
            nuevo = (s[:s.index(INICIO)] + sec + s[s.index(FIN) + len(FIN):]) if INICIO in s and FIN in s else s.rstrip("\n") + "\n\n" + sec + "\n"
            if nuevo != s:
                if check:
                    malos.append(f"{p.relative_to(RAIZ)}: la sección de la eficiencia no es la que sale de eficiencia.json")
                else:
                    p.write_text(nuevo, encoding="utf-8")
                    print(f"  escrito {p.relative_to(RAIZ)}")
    for m in malos:
        print(f"  ✗ {m}")
    if not malos:
        print("  cada familia tiene su línea base, ningún comando subió sin razón y su diseño lo dice")
    return 1 if malos else 0


def evolucion(minimo: int = 12) -> list[dict]:
    """El costo del mismo comando sobre la misma entidad, de su primera corrida publicada a la última.

    Por familia: la mediana del cambio entre pares (comando, carpeta) que corrieron en dos rondas distintas, y
    las medianas de tokens de la primera y de la última. Cuenta solo la primera corrida de cada comando en su
    ronda (no `repetidas/`) y solo las que terminaron bien. Una familia con menos de `minimo` pares no tiene
    comparación suficiente y sale sin cambio.
    """
    import re
    import statistics as st
    out = []
    for d in sorted((RAIZ / "tests" / "evidencias" / "familias").iterdir()):
        corr: dict = {}
        for f in d.glob("ronda-*/*/salidas/*.json"):
            r = int(re.search(r"ronda-(\d+)", str(f)).group(1))
            try:
                x = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                continue
            if x.get("estado") == "success" and x.get("tokens"):
                corr.setdefault((x["comando"], f.parent.parent.name), []).append((r, x["tokens"]))
        pares = [(v[0][1], v[-1][1]) for v in (sorted(v) for v in corr.values()) if v[0][0] != v[-1][0]]
        fila = {"familia": d.name, "pares": len(pares)}
        if len(pares) >= minimo:
            fila |= {"cambio_pct": round(100 * (st.median(b / a for a, b in pares) - 1)),
                     "primera": round(st.median(a for a, _ in pares)), "ultima": round(st.median(b for _, b in pares))}
        out.append(fila)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--linea-base", metavar="FAMILIA")
    ap.add_argument("--evolucion", action="store_true", help="el costo del mismo comando, de la primera ronda a la última")
    a = ap.parse_args()
    if a.evolucion:
        print(json.dumps(evolucion(), ensure_ascii=False, indent=1))
        sys.exit(0)
    if a.linea_base:
        fam = RAIZ / "families" / f"criterio-{a.linea_base}"
        if not (fam / "familia.json").is_file():
            sys.exit(f"no existe la familia {a.linea_base}")
        linea_base(fam)
        sys.exit(0)
    sys.exit(escribir(a.check))
