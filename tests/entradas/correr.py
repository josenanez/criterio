#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La prueba de las entradas: cada agente, pedido en palabras, contra Claude Code real.

    python3 tests/entradas/correr.py --carpeta ~/Projects/criterio-prueba
    python3 tests/entradas/correr.py --carpeta ~/Projects/criterio-prueba --solo clara   # reemplaza solo sus filas
    python3 tests/entradas/correr.py --resumen tests/entradas/resultados.json

La entrada de cada agente (decisión 0027) elige el comando que resuelve el pedido. Esa elección la
hace el modelo de lenguaje (LLM), así que no se prueba en verificar.py: se prueba aquí, con los
plugins instalados y Claude Code en modo no interactivo (`claude -p`), un pedido a la vez.

**Solo se mide la elección, no el trabajo.** Apenas la entrada invoca el comando que eligió, la
corrida se detiene: lo que haría ese comando lo prueban las rondas de cada familia. Así cada pedido
cuesta un turno del modelo, no una corrida completa. Las herramientas que escriben o ejecutan quedan
bloqueadas (`--disallowedTools`), por si algo llegara más lejos.

Lo que cuenta como acierto, según lo que pide `pedidos.json`:

    comando    invocó ese comando
    pregunta   no invocó nada y terminó preguntando
    entrada    no invocó nada y dio la entrada del otro agente
    ninguno    no invocó nada y no hizo el trabajo por su cuenta
    menu       no invocó nada y mostró lo que sabe hacer

Escribe `resultados.json` y `RESULTADOS.md` junto a este archivo, con el acierto y su intervalo del
95 %, como las rondas. Usa la librería estándar y el `claude` del equipo.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COMANDO = re.compile(r"(criterio-[a-z]+(?:-[a-z]+)*):([a-z][a-z-]*)")


def instalar(claude: str, carpeta: Path, plugins: set) -> None:
    """La carpeta de la prueba con los plugins de una rama, sin tocar lo que la persona tiene
    instalado: se instalan a nivel de proyecto desde CRITERIO_MARKETPLACE y, si no es «criterio»,
    los de «criterio» quedan apagados aquí para que no corran dos versiones del mismo comando."""
    mkt = os.environ.get("CRITERIO_MARKETPLACE", "criterio")
    carpeta.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q"], cwd=carpeta)
    for p in sorted(plugins):
        subprocess.run([claude, "plugin", "install", f"{p}@{mkt}", "--scope", "project"], cwd=carpeta, capture_output=True)
    if mkt != "criterio":
        ruta = carpeta / ".claude" / "settings.json"
        s = json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else {}
        s.setdefault("enabledPlugins", {}).update({f"{p}@criterio": False for p in plugins})
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if not n:
        return 0.0, 0.0
    p = k / n
    c = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    return max(0.0, centro - c), min(1.0, centro + c)


def correr(claude: str, carpeta: Path, p: dict, timeout: int) -> dict:
    """Un pedido: lo que invocó, lo que dijo al final y cuánto tardó."""
    propio = f"{p['plugin']}:{p['agente']}"
    cmd = [claude, "-p", p["pedido"], "--output-format", "stream-json", "--verbose",
           "--allowedTools", "Skill", "Read", "Glob",
           "--disallowedTools", "Bash", "Write", "Edit", "NotebookEdit", "WebFetch", "WebSearch"]
    inicio = time.time()
    proc = subprocess.Popen(cmd, cwd=carpeta, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    invocado, texto, error = None, [], None
    try:
        for linea in proc.stdout:
            if time.time() - inicio > timeout:
                error = f"más de {timeout} s"
                break
            try:
                ev = json.loads(linea)
            except json.JSONDecodeError:
                continue
            if ev.get("type") == "assistant":
                for parte in (ev.get("message") or {}).get("content") or []:
                    if parte.get("type") == "text":
                        texto.append(parte.get("text") or "")
                    elif parte.get("type") == "tool_use" and parte.get("name") in ("Skill", "SlashCommand"):
                        m = COMANDO.search(json.dumps(parte.get("input") or {}, ensure_ascii=False))
                        if m and m.group(0) != propio:
                            invocado = m.group(0)
            elif ev.get("type") == "result":
                if ev.get("result"):
                    texto.append(ev["result"])
                if ev.get("is_error"):
                    error = ev.get("result") or "error"
            if invocado:
                break
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
    if not invocado and not texto and proc.returncode not in (0, None, -15):
        error = error or (proc.stderr.read() if proc.stderr else "")[:400] or f"salió con {proc.returncode}"
    return {"invocado": invocado, "texto": "\n".join(texto).strip()[-1500:], "segundos": round(time.time() - inicio, 1),
            "error": error}


def calificar(p: dict, r: dict) -> tuple[bool, str]:
    e, inv, t = p["espera"], r["invocado"], r["texto"]
    if r["error"] and not inv and not t:
        return False, f"no corrió: {r['error']}"
    if "comando" in e:
        return inv == e["comando"], f"invocó {inv}" if inv else "no invocó nada"
    if inv:
        return False, f"invocó {inv}"
    if "pregunta" in e:
        # Preguntar es pedirle a la persona que elija, con signo de pregunta o sin él: «Dime cuál y
        # la corro» pide la elección igual que «¿Cuál corro?». Sin esto, en la corrida del 11 de
        # diciembre C4 y C15 listaron las opciones y pidieron elegir, y salieron como «no preguntó».
        cola = t[-400:]
        pide = "?" in cola or re.search(r"\b(dime|d[ií]game|elige|escoge|ind[ií]came|tell me|which one|choose|pick)\b", cola, re.I)
        return bool(pide), "preguntó" if pide else "no preguntó"
    if "entrada" in e:
        ok = f"/{e['entrada']}" in t or e["entrada"] in t
        return ok, f"dio la entrada {e['entrada']}" if ok else "no dio la entrada del otro agente"
    if "menu" in e:
        return len(t) > 80, "mostró lo que sabe hacer" if len(t) > 80 else "no mostró nada"
    return True, "no hizo el trabajo por su cuenta"


def coma(x: float) -> str:
    return f"{x:.1f}".replace(".", ",")


def escribir(filas: list[dict], destino: Path, fecha: str | None = None) -> None:
    k, n = sum(f["ok"] for f in filas), len(filas)
    lo, hi = wilson(k, n)
    d = {"fecha": fecha or dt.date.today().isoformat(), "aciertos": k, "pedidos": n,
         "intervalo_95": [round(lo * 100, 1), round(hi * 100, 1)], "filas": filas}
    (destino / "resultados.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    l = ["# La prueba de las entradas · resultados", "",
         (f"Corrida del {d['fecha']} con Claude Code en modo no interactivo: **los {n} pedidos** eligieron bien "
          f"(intervalo del 95 %: {coma(d['intervalo_95'][0])} % o más). " if n and k == n else
          f"Corrida del {d['fecha']} con Claude Code en modo no interactivo: **{k} de {n} pedidos** eligieron bien "
          f"({coma(100 * k / n if n else 0)} %; intervalo del 95 %: {coma(d['intervalo_95'][0])} a {coma(d['intervalo_95'][1])} %). ") +
         "Se mide la elección del comando, no su trabajo: eso lo prueban las rondas de cada familia.", "",
         "| # | Pedido | Lo esperado | Lo que hizo | |", "|---|---|---|---|---|"]
    for f in filas:
        l.append(f"| {f['id']} | `{f['pedido']}` | {f['como']} | {f['resultado']} | {'✅' if f['ok'] else '❌'} |")
    (destino / "RESULTADOS.md").write_text("\n".join(l) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="La prueba de las entradas, contra Claude Code real.")
    ap.add_argument("--carpeta", type=Path, default=Path.cwd(), help="donde se abre Claude; por defecto, aquí")
    ap.add_argument("--solo", default=None, help="un agente: clara, fidel…")
    ap.add_argument("--claude", default="claude")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--instalar", action="store_true",
                    help="instala en --carpeta, a nivel de proyecto, los plugins de los pedidos desde "
                         "CRITERIO_MARKETPLACE (por omisión «criterio») y apaga los de «criterio» si es otro")
    ap.add_argument("--recalificar", action="store_true",
                    help="vuelve a calificar resultados.json con la regla actual, sin correr nada")
    a = ap.parse_args()
    pedidos = json.loads((AQUI / "pedidos.json").read_text(encoding="utf-8"))["pedidos"]
    if a.recalificar:
        por_id = {p["id"]: p for p in pedidos}
        previo = json.loads((AQUI / "resultados.json").read_text(encoding="utf-8"))
        filas = previo["filas"]
        for f in filas:
            r = {"invocado": (f["resultado"].split("invocó ", 1)[1] if f["resultado"].startswith("invocó ") else None),
                 "texto": f.get("texto") or "", "error": None}
            f["ok"], f["resultado"] = calificar(por_id[f["id"]], r)
        escribir(filas, AQUI, previo.get("fecha"))
        print(f"  {sum(f['ok'] for f in filas)} de {len(filas)}, recalificados")
        return 0
    if a.instalar:
        instalar(a.claude, a.carpeta.expanduser(), {p["plugin"] for p in pedidos})
    if a.solo:
        pedidos = [p for p in pedidos if p["agente"] == a.solo]
    filas = []
    for p in pedidos:
        r = correr(a.claude, a.carpeta.expanduser(), p, a.timeout)
        ok, que = calificar(p, r)
        filas.append({"id": p["id"], "pedido": p["pedido"], "como": p["como"], "ok": ok, "resultado": que,
                      "segundos": r["segundos"], "texto": r["texto"]})
        print(f"  {'✅' if ok else '❌'} {p['id']:4} {p['pedido'][:70]:70} → {que} ({r['segundos']} s)", flush=True)
    nuevas = filas
    # Con --solo, las filas de ese agente reemplazan las suyas en la corrida anterior: el resultado
    # sigue siendo de los 44 pedidos, no de un subconjunto.
    previo = AQUI / "resultados.json"
    if a.solo and previo.exists():
        nuevas_ids = {f["id"] for f in filas}
        filas = [f if f["id"] not in nuevas_ids else next(x for x in nuevas if x["id"] == f["id"])
                 for f in json.loads(previo.read_text(encoding="utf-8"))["filas"]]
        filas += [f for f in nuevas if f["id"] not in {x["id"] for x in filas}]
    escribir(filas, AQUI)
    k = sum(f["ok"] for f in filas)
    print(f"\n  {k} de {len(filas)} · RESULTADOS.md y resultados.json en {AQUI}")
    return 0 if all(f["ok"] for f in nuevas) and k == len(filas) else 1


if __name__ == "__main__":
    sys.exit(main())
