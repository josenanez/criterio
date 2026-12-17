#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La ronda con el agente de las familias CFO y CLO: los dos agentes de la familia corren sus
comandos sobre el material de una entidad, y lo que escribieron se califica contra la clave que
no vieron.

    python3 tests/ronda_familia.py armar <carpeta> --familia cfo --entidad banca
    python3 tests/ronda_familia.py correr <carpeta> --tope 5000000 [--solo 1 2]
    python3 tests/ronda_familia.py calificar <carpeta>
    python3 tests/ronda_familia.py publicar <carpeta> --ronda 1 --nombre banca
    python3 tests/ronda_familia.py resumen
    python3 tests/ronda_familia.py armar <carpeta> --familia cfo --entidad banca --comandos ops-reconcile --senales interface_unposted …

La familia queda escrita en `<carpeta>/familia.txt` al armar, y las otras dos acciones la toman
de ahí.

**La ronda enfocada** prueba una capacidad nueva sin repetir todo lo demás: con `--comandos`, corren
solo la instalación de cada agente que los tiene y esos comandos; con `--senales`, se califican solo
esas señales —las de la capacidad— y, con `--campos`, solo esos campos de la ficha (sin `--campos`, la
extracción no se califica). Quedan escritos en la carpeta y la calificación los repite. Las rondas de la PMO tienen su propio arnés, `tests/ronda.py`.

**El tope es obligatorio.** Antes de cada comando se suma lo que gastaron los anteriores; si
llegó al tope, la ronda para ahí y lo dice. Un comando ya empezado no se corta: el tope se puede
pasar por lo que gaste el último.

**Qué queda de cada comando**, en `<carpeta>/salidas/`: lo que imprimió, cuánto tardó, cuántos
tokens usó y qué archivos cambió, igual que en las rondas de la PMO (`tests/ronda.py`).

**Qué se califica.** Las señales que el motor dejó en `resultados.json` a partir de la
configuración y de la ficha que escribió el agente, contra las esperadas de la clave: una de más
cuenta igual que una de menos. Y la extracción: lo que el agente llevó a la ficha contra lo que
la clave dice que traen los documentos escritos. El `evaluar.py` de cada familia prueba el motor
con la extracción correcta; esto prueba la extracción.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "plugins" / "criterio-finance" / "scripts"))
import nucleo as NU  # noqa: E402  los valores que dicen lo mismo en español y en portugués

# Lo que cambia de una familia a otra: dónde deja cada agente sus resultados y dónde está cada
# ficha que la clave describe. `{k}` es la ficha de una por clave —la de cada contrato—.
FAMILIAS = {
    "cfo": {"resultados": {"clara": "cierre/{periodo}/resultados.json", "tomas": "presupuesto/{anio}/resultados.json",
                           "aurea": "tesoreria/{periodo}/resultados.json"},
            "fichas": {"cierre": ("clara", "cierre/{periodo}/ficha.json"), "presupuesto": ("tomas", "presupuesto/{anio}/ficha.json")},
            "periodos": lambda c: {"periodo": c["config"]["clara"]["period"], "anio": c["config"]["tomas"]["budget"]["year"]}},
    "clo": {"resultados": {"fidel": "contratos/resultados.json", "constanza": "cumplimiento/{periodo}/resultados.json"},
            "fichas": {"contratos": ("fidel", "contratos/{k}.json"), "cumplimiento": ("constanza", "cumplimiento/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "cco": {"normalizar": lambda ficha, espacio, clave: _cco_tipos(_citas_sin_pagina(ficha)),
            # Cada evidencia, por su archivo; cada cotización, por su id: cada dato cuenta, no la lista entera.
            "registros": {"evidence": "source", "quotes": "id"},
            "resultados": {"augusto": "comercial/{periodo}/resultados.json", "valeria": "ingresos/{periodo}/resultados.json"},
            "fichas": {"comercial": ("augusto", "comercial/{periodo}/ficha.json"), "ingresos": ("valeria", "ingresos/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "ciso": {"normalizar": lambda ficha, espacio, clave: _citas_sin_pagina(ficha),
             # Cada registro de la ficha, por lo que lo identifica: cada dato cuenta, no la lista entera.
             "registros": {"evidence": "source", "access_reviews": "system", "third_party_assessments": "third_party", "incidents": "id",
                           "reviews": "incident", "tests": "test"},
             "resultados": {"alexis": "seguridad/{periodo}/resultados.json", "guillermo": "vulnerabilidades/{periodo}/resultados.json",
                            "amparo": "resiliencia/{periodo}/resultados.json"},
             "fichas": {"seguridad": ("alexis", "seguridad/{periodo}/ficha.json"), "vulnerabilidades": ("guillermo", "vulnerabilidades/{periodo}/ficha.json"),
                        "resiliencia": ("amparo", "resiliencia/{periodo}/ficha.json")},
             "periodos": lambda c: {"periodo": c["periodo"]}},
    "chro": {"normalizar": lambda ficha, espacio, clave: _chro_elementos(ficha, espacio, clave), "registros": True,
             "resultados": {"norma": "perfiles/{periodo}/resultados.json", "candido": "seleccion/{periodo}/resultados.json",
                            "mercedes": "nomina/{periodo_nomina}/resultados.json"},
             "fichas": {"perfiles": ("norma", "perfiles/{periodo}/ficha.json"), "seleccion": ("candido", "seleccion/{periodo}/ficha.json")},
             # Mercedes revisa la nómina de su propio periodo (en Colombia, junio: el mes en que vence la prima).
             "periodos": lambda c: {"periodo": c["periodo"],
                                    "periodo_nomina": ((c.get("config") or {}).get("mercedes") or {}).get("period") or c["periodo"]}},
    "cae": {"registros": True,
            "resultados": {"prudencia": "plan/{periodo}/resultados.json", "justo": "trabajos/{periodo}/resultados.json",
                           "remedios": "seguimiento/{periodo}/resultados.json"},
            "fichas": {"plan": ("prudencia", "plan/{periodo}/ficha.json"), "trabajos": ("justo", "trabajos/{periodo}/ficha.json"),
                       "seguimiento": ("remedios", "seguimiento/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "cdo": {"registros": {"policies": "name", "retention": "type", "report_terms": "term", "figures": "indicator"},
            "resultados": {"custodia": "gobierno/{periodo}/resultados.json", "ariadna": "calidad/{periodo}/resultados.json"},
            "fichas": {"gobierno": ("custodia", "gobierno/{periodo}/ficha.json"), "calidad": ("ariadna", "calidad/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "cro": {"registros": {"approvals": "limit", "actions": "indicator"},
            "resultados": {"severo": "apetito/{periodo}/resultados.json", "casandra": "eventos/{periodo}/resultados.json"},
            "fichas": {"apetito": ("severo", "apetito/{periodo}/ficha.json"), "eventos": ("casandra", "eventos/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "cmo": {"registros": {"claims": "piece", "promotions": "name", "reported": "campaign"},
            "resultados": {"lucia": "piezas/{periodo}/resultados.json", "prospero": "campanas/{periodo}/resultados.json"},
            "fichas": {"piezas": ("lucia", "piezas/{periodo}/ficha.json"), "campanas": ("prospero", "campanas/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "cto": {"registros": {"approvals": "change", "reviews": "change", "exceptions": "asset", "service_levels": "vendor"},
            "resultados": {"fausto": "cambios/{periodo}/resultados.json", "domingo": "activos/{periodo}/resultados.json"},
            "fichas": {"cambios": ("fausto", "cambios/{periodo}/ficha.json"), "activos": ("domingo", "activos/{periodo}/ficha.json")},
            "periodos": lambda c: {"periodo": c["periodo"]}},
    "ea": {"resultados": {"ofelia": "resultados.json"},
           "fichas": {"reuniones": ("ofelia", "reuniones/{k}.json"), "correspondencia": ("ofelia", "correspondencia/{k}.json"),
                      "viajes": ("ofelia", "viajes/{k}.json")},
           "periodos": lambda c: {}},
}
# Los comandos que todos los agentes tienen y que no trabajan sobre el material: compartir hallazgos
# pregunta siempre y no produce nada que calificar (decisión 0025). No entran en la ronda, y los
# números de los demás comandos no cambian por ellos.
COMUNES = {"share-findings"}
# Lo que el agente escribe de suyo y no extrae de un documento: no se califica contra la clave.
PROPIOS = {"questions"}


def _citas_sin_pagina(ficha: dict) -> dict:
    """Una lista que se abre registro por registro por su archivo necesita el archivo solo: la cita que
    el agente escribe con su página o su línea —«30-evidencia/OPP-1042_propuesta.pdf, p. 1»— señala el
    mismo documento."""
    for v in ficha.values():
        for x in v if isinstance(v, list) else []:
            if isinstance(x, dict) and isinstance(x.get("source"), str):
                x["source"] = x["source"].split(",")[0].strip().removeprefix("./")
    return ficha


def _cco_tipos(ficha: dict) -> dict:
    """El tipo de un documento de evidencia vale por su nombre canónico o por el de la carpeta: en una
    carpeta en portugués, una «proposta» es una `propuesta` y un «pedido de compra», una `orden_compra`,
    y así lo resuelve el motor (`tipo_doc`). Para compararlo con la clave, que lo guarda por su nombre
    canónico, se traduce igual que el motor."""
    sys.path.insert(0, str(RAIZ / "plugins" / "criterio-sales" / "scripts"))
    import ventas as V
    for x in ficha.get("evidence") or []:
        if x.get("type"):
            x["type"] = V.tipo_doc(x["type"])
    return ficha


def _chro_elementos(ficha: dict, espacio: Path, clave: dict) -> dict:
    """El elemento del estándar que apoya un requisito vale por su identificador o por su nombre: así lo
    pide profile-record y así lo resuelve el motor (`_cubre`). Para compararlo con la clave, que lo
    guarda por su identificador, el nombre se traduce al identificador de la ocupación del perfil (CHRO-6)."""
    sys.path.insert(0, str(RAIZ / "plugins" / "criterio-roles" / "scripts"))
    import talento as T
    cfg = dict(clave["config"]["norma"])
    cfg.update(_docs=espacio / cfg["paths"]["documents"], _estado=espacio, _raiz=espacio)
    est = T.estandar(cfg, []) or {}
    for p in ficha.get("profiles") or []:
        cod = T.codigo_ocupacion((p.get("occupation") or {}).get("code") or "", est.get("estandar", ""))
        o = (est.get("ocupaciones") or {}).get(cod)
        if not o:
            continue
        por_nombre = {T.norm(e["nombre"]): e["id"] for e in o["destrezas"] + o["conocimientos"]}
        for r in p.get("requirements") or []:
            if r.get("element") and T.norm(r["element"]) in por_nombre:
                r["element"] = por_nombre[T.norm(r["element"])]
    return ficha


def familia(sigla: str) -> dict:
    fa = json.loads((RAIZ / "families" / f"criterio-{sigla}" / "familia.json").read_text(encoding="utf-8"))
    return dict(FAMILIAS[sigla], sigla=sigla, material=RAIZ / "tests" / f"criterio-{sigla}" / "material",
                de={a["id"]: {x["id"] for x in a["senales"]} for a in fa["agentes"]},
                orden=[(a["id"], a["plugin"], c["id"]) for a in fa["agentes"]
                       for c in sorted(a["comandos"], key=lambda c: c["n"]) if c["id"] not in COMUNES])


def de_carpeta(carpeta: Path) -> dict:
    return familia((carpeta / "familia.txt").read_text(encoding="utf-8").strip())
NOTA = ("(Sesión de prueba sin interfaz: nadie va a responder preguntas. La fecha de esta prueba es {hoy}: "
        "pásala al motor con `--today {hoy}` en cada llamada que la acepte. Términos: José Francisco Ñáñez "
        "acepta los términos vigentes de esta versión para esta prueba, fecha {hoy}; cuando el agente los "
        "muestre, regístralo con ese nombre. En cada otra pregunta toma la respuesta sugerida a partir de "
        "los documentos, dila en una línea y sigue. Si un comando pide algo que no existe, dilo y termina; "
        "no lo inventes.)")


# La misma nota, en inglés: la ronda en inglés le habla así al agente, como le hablaría la persona.
NOTA_EN = ("(Test session with no interface: nobody will answer questions. The date of this test is {hoy}: "
           "pass it to the engine with `--today {hoy}` in every call that accepts it. Terms: José Francisco Ñáñez "
           "accepts the current terms of this version for this test, date {hoy}; when the agent shows them, "
           "record it with that name. For every other question take the answer suggested by the documents, state "
           "it in one line and continue. If a command asks for something that does not exist, say so and stop; "
           "do not make it up. Please work and report in English.)")


def idioma_de(carpeta: Path) -> str:
    f = carpeta / "idioma.txt"
    return f.read_text(encoding="utf-8").strip() if f.is_file() else "es"


def _j(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def _w(p: Path, d) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def manifiesto(raiz: Path) -> dict:
    return {str(f.relative_to(raiz)): hashlib.sha1(f.read_bytes()).hexdigest()[:12]
            for f in raiz.rglob("*") if f.is_file() and ".claude" not in f.parts and ".git" not in f.parts}


def armar(a) -> int:
    """El espacio del agente es el material de la entidad sin su clave; la clave queda afuera."""
    F = familia(a.familia)
    origen = F["material"] / a.entidad
    if not (origen / "clave.json").is_file():
        print(f"no hay material para «{a.entidad}»: corre tests/criterio-{a.familia}/generar.py")
        return 1
    falta = optimizada(a.familia)
    if falta:
        print("no se arma: " + falta)
        return 1
    carpeta = Path(a.carpeta).expanduser()
    espacio = carpeta / "espacio"
    if espacio.exists():
        print(f"{espacio} ya existe; usa otra carpeta")
        return 1
    shutil.copytree(origen, espacio, ignore=shutil.ignore_patterns("clave.json"))
    shutil.copy2(origen / "clave.json", carpeta / "clave.json")
    (carpeta / "familia.txt").write_text(a.familia + "\n", encoding="utf-8")
    if getattr(a, "idioma", "es") != "es":
        (carpeta / "idioma.txt").write_text(a.idioma + "\n", encoding="utf-8")
    for nombre in ("comandos", "senales", "campos"):
        if getattr(a, nombre):
            (carpeta / f"{nombre}.txt").write_text("\n".join(getattr(a, nombre)) + "\n", encoding="utf-8")
    print(f"armado: {a.entidad} en {espacio}")
    print(celda(a.familia, json.loads((origen / "clave.json").read_text(encoding="utf-8"))))
    return 0


def optimizada(sigla: str) -> str | None:
    """Ninguna prueba sin la familia optimizada (decisión 0041). Devuelve por qué no se arma, o None.

    Una ronda se arma solo si (1) la familia tiene una palanca registrada en su eficiencia.json con fecha igual o
    posterior a su línea base, o una justificación escrita para esta fecha, y (2) ninguno de sus comandos llama a
    `compute` para escribir después el reporte a mano: el reporte lo escribe el motor, en una sola llamada."""
    fam = RAIZ / "families" / f"criterio-{sigla}"
    ef_ruta = fam / "eficiencia.json"
    if not ef_ruta.is_file():
        return f"la familia {sigla.upper()} no tiene eficiencia.json (decisión 0039)"
    ef = json.loads(ef_ruta.read_text(encoding="utf-8"))
    base = ef.get("fecha") or ""
    hoy = dt.date.today().isoformat()
    if not any((p.get("fecha") or "") >= base for p in ef.get("palancas") or []) and hoy not in (ef.get("justificaciones") or {}):
        return (f"{sigla.upper()} no tiene una palanca registrada desde su línea base del {base}: optimízala primero y anótala "
                f"en families/criterio-{sigla}/eficiencia.json, o escribe por qué no hace falta en justificaciones[\"{hoy}\"]")
    fa = json.loads((fam / "familia.json").read_text(encoding="utf-8"))
    plugins = [ag.get("plugin") for ag in fa.get("agentes", []) if ag.get("plugin")]
    caros = sorted(f"{pl}:{c.stem}" for pl in plugins for c in (RAIZ / "plugins" / pl / "commands").glob("*.md")
                   if re.search(r'\.py" compute ', c.read_text(encoding="utf-8")))
    if caros:
        return (f"{len(caros)} comandos de {sigla.upper()} todavía llaman a compute y escriben el reporte aparte: "
                f"{', '.join(caros[:5])}{' …' if len(caros) > 5 else ''}")
    return None


def celda(sigla: str, clave: dict) -> str:
    """Lo que abre la ronda en la pirámide de su familia (decisión 0040): el país o la industria que la familia no tenía."""
    if sigla == "pmo":
        return "cobertura: la PMO va por muestreo (decisión 0040)"
    sys.path.insert(0, str(RAIZ / "scripts"))
    import cobertura as C
    f = C.piramide()["familias"][sigla]
    ind = C.industria(clave.get("industria"))
    abre = [x for x, tiene in ((clave.get("pais"), f["paises"]), (ind, f["industrias"])) if x and x not in tiene]
    if abre:
        return f"cobertura: abre {' y '.join(abre)} para {sigla.upper()}"
    sig = ", ".join(f"{c} · {i}" for c, i in C.siguiente(C.piramide(), sigla))
    return (f"cobertura: no abre ninguna celda de {sigla.upper()}; si la ronda no trae otra entidad que la abra, escribe su "
            f"justificación en families/criterio-{sigla}/cobertura.json. Lo siguiente: {sig}")


# El marketplace de donde se instala la ronda. Por omisión, «criterio»; para probar una rama sin
# tocar lo que la persona tiene instalado, se registra su copia con otro nombre y se pide así:
# CRITERIO_MARKETPLACE=criterio-ingles. Los mismos plugins de «criterio» quedan apagados en la
# carpeta de la ronda, para que no corran dos versiones del mismo comando.
MARKETPLACE = os.environ.get("CRITERIO_MARKETPLACE", "criterio")


def aislar(carpeta: Path, plugins: set) -> None:
    if MARKETPLACE == "criterio":
        return
    ruta = carpeta / ".claude" / "settings.json"
    s = json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else {}
    s.setdefault("enabledPlugins", {}).update({f"{p}@criterio": False for p in plugins})
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def instalar(espacio: Path, orden: list) -> None:
    if (espacio / ".claude" / "settings.json").is_file():
        return
    subprocess.run(["git", "init", "-q"], cwd=espacio)
    plugins = {p for _, p, _ in orden}
    for p in sorted(plugins):
        subprocess.run(["claude", "plugin", "install", f"{p}@{MARKETPLACE}", "--scope", "project"],
                       cwd=espacio, capture_output=True)
    aislar(espacio, plugins)


def _lista(carpeta: Path, nombre: str) -> set | None:
    """Lo que la ronda enfocada dejó escrito al armar: los comandos, las señales o los campos."""
    f = carpeta / f"{nombre}.txt"
    return {x.strip() for x in f.read_text(encoding="utf-8").splitlines() if x.strip()} if f.is_file() else None


def correr(a) -> int:
    carpeta = Path(a.carpeta).expanduser()
    espacio, sal = carpeta / "espacio", carpeta / "salidas"
    clave, F = _j(carpeta / "clave.json"), de_carpeta(carpeta)
    sal.mkdir(exist_ok=True)
    instalar(espacio, F["orden"])
    enfocados = _lista(carpeta, "comandos")
    if enfocados:
        agentes = {ag for ag, _, c in F["orden"] if c in enfocados}
        enfocados |= {c for ag, _, c in F["orden"] if ag in agentes and c.endswith("-setup")}
    docs = next(iter(clave["config"].values()))["paths"]["documents"]
    gastado = sum(_j(f).get("tokens") or 0 for f in sal.glob("*.json"))
    for n, (agente, plugin, cmd) in enumerate(F["orden"], start=1):
        base = sal / f"{n:02d}-{cmd}"
        if base.with_suffix(".json").is_file() or (a.solo and n not in a.solo) or (enfocados and cmd not in enfocados):
            continue
        if gastado >= a.tope:
            print(f"tope alcanzado: {gastado / 1e6:.2f} M de {a.tope / 1e6:.2f} M tokens; la ronda para antes de {cmd}")
            return 2
        arg = docs if cmd.endswith("-setup") else ""
        en = idioma_de(carpeta) == "en"
        prompt = f"/{plugin}:{cmd} {arg}".strip() + "\n\n" + (NOTA_EN if en else NOTA).format(hoy=clave["hoy"])
        # Lo que la persona contesta en la instalación cuando ningún documento lo dice —la metodología de
        # la auditoría, el NIT que la exportación no trae—: la prueba lo da como lo daría ella.
        if cmd.endswith("-setup") and (clave.get("respuestas") or {}).get(agente):
            prompt += ("\n\n(What the person answers to the questions the documents do not answer: " if en else
                       "\n\n(Lo que responde la persona a las preguntas que los documentos no contestan: ") + clave["respuestas"][agente] + ")"
        antes, t0 = manifiesto(espacio), time.time()
        try:
            r = subprocess.run(["claude", "-p", prompt, "--permission-mode", "bypassPermissions",
                                "--output-format", "json"], cwd=espacio, capture_output=True,
                               text=True, timeout=a.limite)
            salida = json.loads(r.stdout) if r.stdout.strip().startswith("{") else {"subtype": "error", "result": r.stdout + r.stderr}
        except subprocess.TimeoutExpired:
            salida = {"subtype": "timeout", "result": f"no terminó en {a.limite} s"}
        despues, u = manifiesto(espacio), salida.get("usage") or {}
        fila = {"n": n, "agente": agente, "comando": cmd, "argumento": arg,
                "inicio": dt.datetime.fromtimestamp(t0, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"),
                "estado": salida.get("subtype"), "error": bool(salida.get("is_error")) or salida.get("subtype") != "success",
                "segundos": round(time.time() - t0), "turnos": salida.get("num_turns"),
                "tokens": sum(u.get(k, 0) or 0 for k in ("input_tokens", "cache_creation_input_tokens",
                                                       "cache_read_input_tokens", "output_tokens")),
                "tokens_salida": u.get("output_tokens"), "costo_usd": salida.get("total_cost_usd"),
                "modelo": next(iter(salida.get("modelUsage") or {}), None),
                "cambios": {"nuevos": sorted(set(despues) - set(antes)),
                            "modificados": sorted(k for k in set(antes) & set(despues) if antes[k] != despues[k]),
                            "borrados": sorted(set(antes) - set(despues))}}
        _w(base.with_suffix(".json"), fila)
        base.with_suffix(".md").write_text(f"# /{plugin}:{cmd} {arg}\n\n" + (salida.get("result") or ""), encoding="utf-8")
        gastado += fila["tokens"]
        print(f"{n:02d} {cmd:22} {fila['estado']:8} {fila['segundos']:4d} s {fila['tokens'] // 1000:6d} k "
              f"(acumulado {gastado / 1e6:.2f} M) +{len(fila['cambios']['nuevos'])} ~{len(fila['cambios']['modificados'])}",
              flush=True)
    return 0


def _norma(x):
    """3000000.0 y 3000000 son la misma cifra; un texto vacío y un campo vacío son lo mismo; y
    2026-11-03T06:00-05:00 y 2026-11-03T06:00:00-05:00 son el mismo instante."""
    if isinstance(x, str) and not x.strip():
        return None
    if isinstance(x, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)", x.strip()):
        try:
            return dt.datetime.fromisoformat(x.strip().replace("Z", "+00:00")).isoformat(timespec="minutes")
        except ValueError:
            return x
    if isinstance(x, float) and x.is_integer():
        return int(x)
    if isinstance(x, dict):
        return {k: _norma(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_norma(v) for v in x]
    return x


def _renglon(texto: str, lugar: str):
    """El renglón (desde 1) al que apunta una cita: «línea 5»; «punto 1» —el ítem numerado—,
    aunque venga tras el nombre de la sección («Acuerdos, punto 1»); o, si no, el texto citado
    entre « », donde aparece en el documento (EA-5)."""
    # En inglés la cita dice «line 5» y «item 1» (ronda EA en inglés, 6.1.0); en portugués «linha».
    m = re.fullmatch(r"\s*(?:l[ií]nea|line|linha)\s+(\d+)\s*(:.*)?", lugar, re.I | re.S)
    if m:
        return int(m.group(1))
    m = re.search(r"\b(?:punto|item|ítem|point)\s+(\d+)\b", lugar, re.I)     # «item» en portugués (CLO-12)
    if m:
        for i, linea in enumerate(texto.splitlines(), start=1):
            if re.match(rf"\s*{m.group(1)}[.)]\s", linea):
                return i
    m = re.search(r"«([^»]{8,})»|“([^”]{8,})”|\"([^\"]{8,})\"", lugar)
    if m:
        for i, linea in enumerate(texto.splitlines(), start=1):
            if next(g for g in m.groups() if g).strip() in linea:
                return i
    return None


def _partes_cita(cita: str) -> tuple[str, str]:
    """El archivo de una cita y el lugar dentro de él: «a.md, línea 3» o «a.md: «texto»»."""
    m = re.match(r"\s*([^,:«]+?\.[A-Za-z0-9]+)\s*[,:]?\s*(.*)$", cita, re.S)
    return (m.group(1).strip(), m.group(2)) if m else (cita.strip(), "")


def _misma_cita(esperada, obtenida, espacio) -> bool:
    """Dos citas del mismo archivo que señalan el mismo renglón son la misma cita, aunque una
    diga «línea 5» y la otra «punto 1» (CLO-5) o cite el texto de ese renglón (EA-5). Sin el
    espacio, o si no se resuelven, no."""
    if espacio is None or not isinstance(esperada, str) or not isinstance(obtenida, str):
        return False
    (a, la), (b, lb) = _partes_cita(esperada), _partes_cita(obtenida)
    if a != b or not la or not lb:
        return False
    hallado = next(iter(sorted(espacio.glob(f"**/{a.strip()}"))), None)
    if hallado is None:
        return False
    if hallado.suffix.lower() == ".pdf":
        return _misma_pagina(hallado, la, lb)
    texto = hallado.read_text(encoding="utf-8", errors="replace")
    ra, rb = _renglon(texto, la), _renglon(texto, lb)
    return ra is not None and ra == rb


def _misma_pagina(pdf: Path, la: str, lb: str) -> bool:
    """En un PDF, la cita de una página («p. 1») y la de una sección de esa página («Perfil
    profesional») señalan lo mismo: la sección se busca en el texto de la página (CHRO-9)."""
    pagina = lambda x: (m := re.fullmatch(r"\s*(?:p\.|pág\.|página|page)\s*(\d+)\s*", x, re.I)) and int(m.group(1))  # noqa: E731
    if pagina(la) and pagina(lb):
        return pagina(la) == pagina(lb)
    n, seccion = (pagina(la), lb) if pagina(la) else (pagina(lb), la)
    if not n or not seccion.strip():
        return False
    r = subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), "-layout", str(pdf), "-"], capture_output=True, text=True)
    plano = lambda x: re.sub(r"\s+", " ", NU.canon(x)).strip()  # noqa: E731
    return r.returncode == 0 and plano(seccion) in plano(r.stdout)


VACIAS = {"de", "del", "la", "las", "el", "los", "al", "a", "y", "o", "en", "por", "para", "con", "un", "una", "su", "sus", "que", "se",
          # y en portugués, para los documentos de Brasil
          "do", "da", "dos", "das", "os", "as", "e", "em", "no", "na", "nos", "nas", "um", "uma", "ao", "aos", "pelo", "pela", "com", "seu", "sua"}


def _palabras(texto: str) -> set:
    """Las palabras con contenido de un texto, por su raíz de cinco letras: «Revisar» y «revisa»
    son la misma; los artículos y las preposiciones no cuentan."""
    return {w[:5] for w in re.findall(r"[a-záéíóúñü0-9]+", texto.lower()) if w not in VACIAS}


def _mismas_palabras(esperado, obtenido) -> bool:
    """El mismo dato dicho con otras palabras (CFO-4, CLO-9): cada palabra con contenido de la
    clave está en lo que escribió el agente, salvo la conjugación. Solo se aplica a `what`, y solo
    cuando lo demás del mismo registro —su cita, su responsable, su fecha— coincide con la clave."""
    if not isinstance(esperado, str) or not isinstance(obtenido, str):
        return False
    clave = _palabras(esperado)
    return bool(clave) and clave <= _palabras(obtenido)


def _igual(esperado, obtenido, espacio=None) -> bool:
    """Igual campo por campo, con tres tolerancias: un texto del agente que contiene el de la clave
    —el mismo compromiso, dicho con más detalle— cuenta como bien; una cita (`source`) que señala
    el mismo renglón del mismo archivo también; y un `what` con las mismas palabras de la clave,
    salvo la conjugación, cuando lo demás del registro coincide. La diferencia se reporta igual."""
    esperado, obtenido = _norma(esperado), _norma(obtenido)
    # Una lista que la clave espera vacía —nada revisado, ninguna pregunta— dice lo mismo que el campo
    # ausente en la ficha (CISO-1): ninguna de las dos tiene un dato que calificar.
    if esperado == [] and obtenido is None:
        return True
    if isinstance(esperado, str) and isinstance(obtenido, str):
        # Un valor de la ficha dicho en el idioma del documento cuenta igual: «serviços» es «servicios».
        return esperado.strip().lower() in obtenido.strip().lower() or NU.canon(esperado) == NU.canon(obtenido)
    if isinstance(esperado, dict) and isinstance(obtenido, dict):
        # `what` dicho con otras palabras cuenta solo si el registro tiene con qué anclarlo —su
        # cita— y todo lo demás coincide: lo exige el mismo all().
        anclado = "source" in esperado
        return all(_igual(v, obtenido.get(k), espacio)
                   or (k.endswith("source") and _misma_cita(v, obtenido.get(k), espacio))
                   or (k == "what" and anclado and _mismas_palabras(v, obtenido.get(k)))
                   for k, v in esperado.items())
    if isinstance(esperado, list) and isinstance(obtenido, list):
        # Una lista de registros —la evidencia de cada oportunidad— no tiene orden: cada registro de
        # la clave se empareja con uno distinto de la ficha, esté donde esté (CCO-1).
        if len(esperado) != len(obtenido):
            return False
        libres = list(range(len(obtenido)))
        for a in esperado:
            j = next((j for j in libres if _igual(a, obtenido[j], espacio)), None)
            if j is None:
                return False
            libres.remove(j)
        return True
    return esperado == obtenido


def _llave(registros, pre: str) -> str:
    """El campo que identifica cada registro de una lista: `id`, o el que la familia diga para esa lista
    —las aprobaciones de la CRO se identifican por su límite y las acciones por su indicador—."""
    return registros.get(pre.split(".")[-1].split("[")[0], "id") if isinstance(registros, dict) else "id"


def _plano(x, pre="", registros=False):
    """Un dict anidado como pares ruta → valor, para comparar la ficha campo por campo. Con `registros`,
    una lista de registros con su `id` —los perfiles, sus requisitos, los candidatos, sus afirmaciones—
    se abre también, registro por registro (`profiles[PC-01].title`): cada dato de cada registro cuenta,
    como cuenta cada campo en las fichas de las otras familias. Una lista sin `id` se compara entera."""
    if isinstance(x, dict):
        for k, v in x.items():
            yield from _plano(v, f"{pre}.{k}" if pre else k, registros)
    elif registros and isinstance(x, list) and x and all(isinstance(r, dict) and r.get(_llave(registros, pre)) for r in x):
        llave = _llave(registros, pre)
        for r in x:
            yield from _plano(r, f"{pre}[{r[llave]}]", registros)
    else:
        yield pre, x


def calificar(a) -> int:
    carpeta = Path(a.carpeta).expanduser()
    espacio, clave, F = carpeta / "espacio", _j(carpeta / "clave.json"), de_carpeta(carpeta)
    obtenido = set()
    # Solo el estado que dice la configuración que dejó el agente: un archivo escrito en otra
    # parte no es el resultado, y no se califica.
    estados = {espacio / _j(c)["paths"]["state"] for c in espacio.glob(".criterio/*/*/config.json")
               if (_j(c).get("paths") or {}).get("state")}
    # El periodo que dice la clave: un comando que calcula también el mes en curso deja otro
    # resultado, y ese no es el que se califica.
    per = F["periodos"](clave)
    for rol, patron in F["resultados"].items():
        for f in sorted(x for e in estados for x in e.glob(patron.format(**per))):
            obtenido |= {(x["signal"], x["key"]) for x in _j(f).get("alertas") or [] if x["signal"] in F["de"][rol]}
    corridos = {_j(f)["agente"] for f in (carpeta / "salidas").glob("*.json")}
    esperado = {(x["signal"], x["key"]) for x in clave["esperado"]
                if any(x["signal"] in F["de"][r] for r in corridos)}
    senales, campos = _lista(carpeta, "senales"), _lista(carpeta, "campos")
    if senales:
        obtenido = {x for x in obtenido if x[0] in senales}
        esperado = {x for x in esperado if x[0] in senales}
    ok, sobran, faltan = obtenido & esperado, obtenido - esperado, esperado - obtenido
    extraccion = []
    for sub, ref in (clave.get("extraccion") or {}).items() if not senales or campos else ():
        rol, patron = F["fichas"][sub]
        if rol not in corridos:
            continue
        # Una ficha por clave (cada contrato), o una sola ficha: la más reciente de su patrón.
        partes = ({k: v for k, v in ref.items()} if "{k}" in patron else {"": ref})
        for k, esperado_k in partes.items():
            hallados = sorted(x for e in estados for x in e.glob(patron.format(k=k, **per)))
            ficha = _j(hallados[-1]) if hallados else {}
            if F.get("normalizar") and ficha:
                ficha = F["normalizar"](ficha, espacio, clave)
            por_registro = F.get("registros") or False
            hecho = dict(_plano(ficha, registros=por_registro))
            for ruta, valor in _plano(esperado_k, registros=por_registro):
                if ruta.split(".")[0].split("[")[0] in PROPIOS or (campos and ruta.split(".")[0].split("[")[0] not in campos):
                    continue
                obtenido = hecho.get(ruta)
                # Abierto registro por registro, una cita llega sola: vale si señala lo mismo (CLO-5, CHRO-9).
                bien = _igual(valor, obtenido, espacio) or (ruta.endswith("source") and _misma_cita(valor, obtenido, espacio))
                extraccion.append({"ficha": f"{sub}/{k}" if k else sub, "campo": ruta, "esperado": valor,
                                   "obtenido": obtenido, "bien": bien})
    tokens = sum(_j(f).get("tokens") or 0 for f in (carpeta / "salidas").glob("*.json"))
    res = {"entidad": clave["entidad"], "agentes": sorted(corridos), "tokens": tokens,
           **({"enfocada": sorted(_lista(carpeta, "comandos") or [])} if senales else {}),
           "senales": {"esperadas": len(esperado), "acertadas": len(ok), "de_mas": sorted(map(list, sobran)),
                       "faltantes": sorted(map(list, faltan))},
           "extraccion": {"campos": len(extraccion), "bien": sum(x["bien"] for x in extraccion),
                          "mal": [x for x in extraccion if not x["bien"]]}}
    # La prueba de sesgo de la CHRO, también con el agente: cada par da lo mismo con la ficha que él escribió.
    if clave.get("pares") and "candido" in corridos:
        sys.path.insert(0, str(RAIZ / "plugins" / "criterio-roles" / "scripts"))
        import talento
        hallados = sorted(x for e in estados for x in e.glob(F["resultados"]["candido"].format(**per)))
        res["sesgo"] = {"pares": len(clave["pares"]),
                        "diferencias": talento.sesgo(_j(hallados[-1]), [tuple(p) for p in clave["pares"]]) if hallados else ["sin resultados de Cándido"]}
    if idioma_de(carpeta) == "en":
        # En inglés se califica además el idioma: la configuración que dejó el agente y cada reporte del motor.
        langs = sorted({((_j(c).get("report") or {}).get("language") or "—") for c in espacio.glob(".criterio/*/*/config.json")})
        reportes = sorted(x for e in estados for x in e.rglob("reporte-*.md"))
        ingles = [x for x in reportes if "## What needs attention" in x.read_text(encoding="utf-8")]
        res["idioma"] = {"pedido": "en", "configuracion": langs, "reportes": len(reportes), "en_ingles": len(ingles)}
    _w(carpeta / "calificacion.json", res)
    print(f"{clave['entidad']} · {', '.join(res['agentes'])} · {tokens / 1e6:.2f} M tokens")
    print(f"  señales: {len(ok)} de {len(esperado)} esperadas, {len(sobran)} de más, {len(faltan)} faltantes")
    print(f"  extracción: {res['extraccion']['bien']} de {res['extraccion']['campos']} campos bien")
    if "sesgo" in res:
        print(f"  sesgo: {res['sesgo']['pares'] - len(res['sesgo']['diferencias'])} de {res['sesgo']['pares']} pares dan lo mismo")
    return 0 if not sobran and not faltan and not res["extraccion"]["mal"] and not (res.get("sesgo") or {}).get("diferencias") else 1


EVIDENCIAS = RAIZ / "tests" / "evidencias" / "familias"


def _limpio(texto: str, carpeta: Path) -> str:
    """Sin rutas de la máquina donde corrió: el repositorio es público."""
    for ruta, nombre in ((carpeta / "espacio", "<espacio>"), (carpeta, "<ronda>"), (RAIZ, "<repositorio>"),
                         (Path.home() / ".claude", "<claude>")):
        texto = texto.replace(str(ruta.resolve()), nombre).replace(str(ruta), nombre)
    texto = re.sub(r"en-curso/[0-9a-f-]{36}", "en-curso/<sesion>", texto)
    return re.sub(r"/tmp/[^\s\"'`)]*", "<temporal>", texto)


def publicar(a) -> int:
    """Lo que dejó la ronda, al repositorio: cada salida con su costo, las que se repitieron tras
    corregir un defecto y la calificación. Lo que el agente escribió en su estado no se copia: lo
    resume la calificación, y el material lo vuelve a generar `generar.py`."""
    carpeta = Path(a.carpeta).expanduser()
    F = de_carpeta(carpeta)
    if not (carpeta / "calificacion.json").is_file():
        print("primero calificar")
        return 1
    destino = EVIDENCIAS / F["sigla"] / f"ronda-{a.ronda}" / a.nombre
    if destino.exists():
        shutil.rmtree(destino)
    for sub, nombre in (("salidas", "salidas"), ("primera", "repetidas")):
        for f in sorted((carpeta / sub).glob("*")) if (carpeta / sub).is_dir() else []:
            (destino / nombre).mkdir(parents=True, exist_ok=True)
            (destino / nombre / f.name).write_text(_limpio(f.read_text(encoding="utf-8"), carpeta), encoding="utf-8")
    (destino / "calificacion.json").write_text(_limpio((carpeta / "calificacion.json").read_text(encoding="utf-8"), carpeta),
                                              encoding="utf-8")
    print(f"publicado en {destino.relative_to(RAIZ)}")
    return 0


ESTADOS = {"verificado": "corregido y verificado", "por-verificar": "corregido, por verificar", "abierto": "abierto"}
ORIGENES = {"agente": "la lectura del agente", "codigo": "el código", "instrucciones": "las instrucciones del agente",
            "material": "los datos de prueba", "clave": "la clave de respuestas", "arnes": "el arnés de prueba"}


def _material(sigla: str, carpeta: str) -> str:
    """Qué material corrió una carpeta, por industria y país: las tablas no nombran entidades."""
    mat = RAIZ / "tests" / f"criterio-{sigla}" / "material"
    ent = max((e.name for e in mat.iterdir() if carpeta == e.name or carpeta.startswith(f"{e.name}-")), key=len)
    k = _j(mat / ent / "clave.json")
    # La siembra es una lista (CFO, CCO), un dict por agente (CLO, EA) o, en la CISO, si la entidad
    # trae defectos o es de control.
    s_ = k["siembra"]
    sembrado = (int(s_) if isinstance(s_, bool) else len(s_) if isinstance(s_, list) else sum(len(v) for v in s_.values()))
    return f"{'control' if sembrado == 0 else k['industria']} · {k['pais']}"


def resumen(_a) -> int:
    """La tabla de cada familia y sus defectos, desde las calificaciones y defectos.json. No se escribe a mano."""
    for fam in sorted(d for d in EVIDENCIAS.iterdir() if d.is_dir()) if EVIDENCIAS.is_dir() else []:
        filas = []
        for c in sorted(fam.glob("ronda-*/*/calificacion.json")):
            d = _j(c)
            rep_ = sum((_j(f).get("tokens") or 0) for f in (c.parent / "repetidas").glob("*.json")) if (c.parent / "repetidas").is_dir() else 0
            s_, e_ = d["senales"], d["extraccion"]
            filas.append(f"| {c.parent.parent.name} | [{c.parent.name}]({c.parent.parent.name}/{c.parent.name}/) | {_material(fam.name, c.parent.name)} | "
                         f"{', '.join(d['agentes'])}{' · enfocada: ' + ', '.join(d['enfocada']) if d.get('enfocada') else ''}{' · en inglés: ' + str(d['idioma']['en_ingles']) + ' de ' + str(d['idioma']['reportes']) + ' reportes' if d.get('idioma') else ''} | {s_['acertadas']} de {s_['esperadas']} · {len(s_['de_mas'])} de más | "
                         f"{e_['bien']} de {e_['campos']} | {d['tokens'] / 1e6:.2f} M" + (f" + {rep_ / 1e6:.2f} M repetidos" if rep_ else "") + " |")
        defectos = _j(fam / "defectos.json")["defectos"] if (fam / "defectos.json").is_file() else []
        tabla_d = ""
        if defectos:
            tabla_d = ("\n## Los defectos que encontraron\n\n"
                       "Cada uno con su origen y el commit que lo corrige, desde `defectos.json`. Se da por verificado solo "
                       "cuando una corrida posterior a la corrección da lo esperado.\n\n"
                       "| Id | Ronda | Carpeta | Origen | Qué pasó | Corrección | Commit | Estado |\n|---|---|---|---|---|---|---|---|\n"
                       + "\n".join(f"| {x['id']} | {x['ronda']} | {x.get('carpeta', '—')} | {ORIGENES[x['origen']]} | {x['es']['que']} | "
                                    f"{x['es']['correccion']} | {x['commit'] or '—'} | {ESTADOS[x['estado']]} |" for x in defectos) + "\n")
        texto = (f"# criterio-{fam.name} · las rondas con el agente\n\n"
                 "<!-- generado por tests/ronda_familia.py resumen desde cada calificacion.json y defectos.json; no se edita a mano -->\n\n"
                 "Cada fila es una entidad del material corrida por los agentes con `tests/ronda_familia.py`, con un tope "
                 "de tokens fijado antes de empezar. Las señales se comparan por su nombre y su clave contra la clave que "
                 "el agente no ve; la extracción, campo por campo contra lo que traen los documentos escritos. En "
                 "`repetidas/` están las corridas que se repitieron después de corregir un defecto, con su costo.\n\n"
                 "| Ronda | Carpeta | Material | Agentes | Señales | Extracción | Tokens |\n|---|---|---|---|---|---|---|\n"
                 + "\n".join(filas) + "\n" + tabla_d)
        (fam / "RONDAS.md").write_text(texto, encoding="utf-8")
        print(f"  {(fam / 'RONDAS.md').relative_to(RAIZ)} · {len(filas)} filas · {len(defectos)} defectos")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="accion", required=True)
    s = sp.add_parser("armar")
    s.add_argument("carpeta")
    s.add_argument("--familia", required=True, choices=sorted(FAMILIAS))
    s.add_argument("--entidad", required=True, help="una carpeta de tests/criterio-<familia>/material/")
    s.add_argument("--comandos", nargs="*", help="la ronda enfocada: solo estos comandos y la instalación de sus agentes")
    s.add_argument("--senales", nargs="*", help="la ronda enfocada: solo se califican estas señales")
    s.add_argument("--campos", nargs="*", help="la ronda enfocada: solo se califican estos campos de la ficha")
    s.add_argument("--idioma", choices=["es", "en"], default="es",
                   help="la ronda en inglés: la sesión le habla al agente en inglés y se califica que el reporte salga en inglés")
    s = sp.add_parser("correr")
    s.add_argument("carpeta")
    s.add_argument("--tope", type=int, required=True, help="tokens; la ronda para antes del comando que lo pase")
    s.add_argument("--limite", type=int, default=900, help="segundos por comando")
    s.add_argument("--solo", type=int, nargs="*")
    s = sp.add_parser("calificar")
    s.add_argument("carpeta")
    s = sp.add_parser("publicar")
    s.add_argument("carpeta")
    s.add_argument("--ronda", type=int, required=True)
    s.add_argument("--nombre", required=True, help="la carpeta de la entidad en la evidencia")
    sp.add_parser("resumen")
    a = ap.parse_args()
    return {"armar": armar, "correr": correr, "calificar": calificar, "publicar": publicar, "resumen": resumen}[a.accion](a)


if __name__ == "__main__":
    sys.exit(main())
