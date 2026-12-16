#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-roles/scripts/talento.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-roles/scripts/talento.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# -*- coding: utf-8 -*-
"""El motor de la familia CHRO: lo que calcula el código para Norma y Cándido.

    python3 talento.py <acción> [opciones]       python3 talento.py --help

Norma (criterio-roles) procesa los perfiles de cargo: cada perfil contra la ocupación de su estándar
—la CUOC del DANE u O*NET—, cada requisito contra las tareas del perfil, lo que la ley del país y la
política de la organización no permiten pedir, el nivel de estudios contra el nivel de competencia de
la ocupación, los perfiles que se solapan y los que pasaron su revisión. Cándido (criterio-talent),
la selección: cada afirmación de la hoja de vida contra su soporte, cada candidato contra el perfil
requisito por requisito, la autorización y la conservación de sus datos, y cada vacante contra su
plazo. Los dos comparten este motor, que vive en criterio-roles y se copia a criterio-talent con
scripts/sincronizar.py, y el núcleo común de las familias (`nucleo.py`).

**El modelo de lenguaje (LLM) extrae; este archivo calcula.** Las tablas —el estándar de ocupaciones,
el registro de vacantes, el de autorizaciones, la exportación del ATS y la base interna— las procesa
el código. Lo que solo trae un documento escrito —el perfil de cargo con sus tareas y sus requisitos,
cada hoja de vida con sus afirmaciones y sus soportes— lo extrae el agente a su ficha, con la cita, y
el código lo cruza.

**Ninguna decisión sobre una persona la toma el agente** (decisión 0031): el motor no rechaza, no
descarta, no da un puntaje y no ordena candidatos por un número. Presenta cada requisito con su
evidencia, en el orden del identificador del candidato. Lo que no se debe tratar —la fotografía, la
edad, el sexo, el estado civil, el origen, la salud— no entra al cálculo: la ficha lo registra solo
para decir que se excluyó.

**Los plazos y los requisitos los fija la organización**: el plazo de cobertura de una vacante, el
tiempo de conservación de los datos, la revisión de los perfiles, el umbral de importancia de O*NET y
la equivalencia de sus niveles de estudios salen de su política. Lo que viene de fuera es la ocupación
con sus destrezas y conocimientos, el nivel de competencia de la CUOC con su nivel de la CINE
(documento de la CUOC 2026, numeral 3.2) y los datos sensibles de la ley de cada país
(`datos_sensibles.json`).

Librería estándar, sin dependencias.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import nucleo as N  # noqa: E402
from nucleo import tx, tv  # noqa: E402,F401
from nucleo import (  # noqa: E402
    _csv, _hoy, _xlsx, alerta, escribir_json, fecha, filas_de, iso, leer_json, marco_reporte, norm, numero,
    ordenar, registro_corridas, rel,
)

ESTRUCTURA = AQUI / "estructura.json"
SUB = {"norma": "perfiles", "candido": "seleccion", "mercedes": "nomina"}
SENSIBLES = AQUI / "datos_sensibles.json"

# ================================================================ las tablas

class Hoja:
    """Una tabla con sus columnas canónicas, por su cabecera o por el mapeo de la configuración, y la
    fila de origen de cada dato para citarla."""

    def __init__(self, ruta: Path, requeridas: list[str], opcionales: list[str], alias: dict, columnas: dict | None = None,
                 filas: list | None = None):
        self.ruta, self.faltan, self.filas, self.mapa, self.cabecera = ruta, [], [], {}, []
        filas = filas_de(ruta) if filas is None else filas
        fijas = {k: norm(v) for k, v in (columnas or {}).items() if v}
        cand = {c: ([fijas[c]] if c in fijas else alias.get(c, [c])) for c in list(requeridas) + list(opcionales)}
        if not filas:
            self.faltan = list(requeridas)
            return
        inicio = 0
        for i, f in enumerate(filas[:15]):
            if any(set(cand[c]) & {norm(x) for x in f} for c in requeridas):
                inicio = i
                break
        self.cabecera = list(filas[inicio])
        cab = [norm(x) for x in filas[inicio]]
        for campo, cs in cand.items():
            for c in cs:
                if c in cab and cab.index(c) not in self.mapa.values():
                    self.mapa[campo] = cab.index(c)
                    break
        self.faltan = [c for c in requeridas if c not in self.mapa]
        if self.faltan:
            return
        for k, f in enumerate(filas[inicio + 1:], start=inicio + 2):
            if not any(str(x).strip() for x in f):
                continue
            d = {c: (str(f[i]).strip() if i < len(f) and f[i] is not None else "") for c, i in self.mapa.items()}
            if not all(d.get(c) for c in requeridas):
                continue
            d["_fila"] = k
            self.filas.append(d)

    def cita(self, x: dict, docs: Path) -> dict:
        return {"archivo": rel(self.ruta, docs), "fila": x.get("_fila")}


# Las carpetas del requerimiento de la fase 3 (sección 6, en portugués): las mismas tablas en otra carpeta. La de siempre
# manda; si no está, la del requerimiento.
ALTERNAS = {"00-referencia": ("00-marco",), "10-perfiles": ("10-perfis",), "20-vacantes": ("20-vagas",),
            "40-autorizaciones": ("30-candidatos",), "50-ats": ("30-candidatos",)}


def carpeta_de(docs: Path, carpeta: str) -> Path:
    """La carpeta de los documentos, o la que el requerimiento de la fase 3 le da a lo mismo."""
    if (docs / carpeta).is_dir():
        return docs / carpeta
    return next((docs / c for c in ALTERNAS.get(carpeta, ()) if (docs / c).is_dir()), docs / carpeta)


def hallar(carpeta: Path, *patrones: str) -> list[Path]:
    """Las tablas de una carpeta cuyo nombre lleva alguno de los patrones."""
    if not carpeta.is_dir():
        return []
    return sorted(p for p in carpeta.rglob("*") if p.is_file() and p.suffix.lower() in (".csv", ".xlsx")
                  and not p.name.startswith((".", "~$")) and any(x in norm(p.stem) for x in patrones))


def leer_tabla(docs: Path, carpeta: str, patrones: tuple, requeridas: list, opcionales: list, alias: dict,
               columnas: dict | None, no_proc: list, que: str) -> Hoja | None:
    rutas = hallar(carpeta_de(docs, carpeta), *patrones)
    if not rutas:
        return None
    t = Hoja(rutas[-1], requeridas, opcionales, alias, columnas)
    if t.faltan:
        no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('{0}: no trae una columna reconocible para {1}; di cuál es en la configuración (columns)', que, ', '.join(t.faltan))})
        return None
    return t


def xlsx_hojas(ruta: Path) -> dict[str, list[list[str]]]:
    """Todas las hojas de un .xlsx por su nombre —los perfiles ocupacionales de la CUOC traen una por
    componente—, con cada celda en su columna."""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    S = "{%s}" % ns["m"]
    out: dict[str, list[list[str]]] = {}
    with zipfile.ZipFile(ruta) as z:
        nombres = z.namelist()
        compartidas = []
        if "xl/sharedStrings.xml" in nombres:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(f"{S}si"):
                compartidas.append("".join(t.text or "" for t in si.iter(f"{S}t")))
        rels = {}
        if "xl/_rels/workbook.xml.rels" in nombres:
            for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")):
                rels[r.get("Id")] = r.get("Target")
        libro = ET.fromstring(z.read("xl/workbook.xml"))
        for h in libro.iter(f"{S}sheet"):
            destino = rels.get(h.get("{%s}id" % ns["r"]), "")
            destino = destino.lstrip("/")
            destino = destino if destino.startswith("xl/") else "xl/" + destino
            if destino not in nombres:
                continue
            filas = []
            for fila in ET.fromstring(z.read(destino)).iter(f"{S}row"):
                celdas: dict[int, str] = {}
                for i, c in enumerate(fila.iter(f"{S}c")):
                    pos = N._col(c.get("r")) if c.get("r") else i
                    v, isx = c.find(f"{S}v"), c.find(f"{S}is")
                    if c.get("t") == "s" and v is not None and v.text is not None:
                        k = int(v.text)
                        celdas[pos] = compartidas[k] if k < len(compartidas) else ""
                    elif isx is not None:
                        celdas[pos] = "".join(t.text or "" for t in isx.iter(f"{S}t"))
                    elif v is not None:
                        celdas[pos] = v.text or ""
                if celdas:
                    filas.append([celdas.get(i, "") for i in range(max(celdas) + 1)])
            out[h.get("name")] = filas
    return out


def _limpio(v) -> str:
    return re.sub(r"\s+", " ", str(v or "").replace("_x000D_", " ")).strip()


def _cabecera(filas: list[list[str]], *columnas: str) -> tuple[int, dict]:
    """La fila de cabecera de una hoja y la posición de cada columna pedida, por su nombre."""
    for i, f in enumerate(filas[:10]):
        cab = [norm(x) for x in f]
        if all(norm(c) in cab for c in columnas):
            return i, {c: cab.index(norm(c)) for c in columnas}
    return -1, {}


# ================================================================ el estándar de ocupaciones

# La CUOC 2026 del DANE, en la descarga oficial de sus perfiles ocupacionales (F-03): una hoja por
# componente, con estos nombres de hoja y de columna. O*NET 31.0 (F-02), en su descarga en Excel: un
# archivo por componente. Los dos se leen de la descarga tal cual; aquí no se teclea una ocupación.
CUOC_HOJAS = {"ocupacion": "Ocupación", "descripcion": "Descripción", "funciones": "Funciones", "denominaciones": "Denominaciones",
              "nivel": "Nivel Competencia", "conocimientos": "Conocimientos", "destrezas": "Destrezas", "afines": "Ocupaciones Afines",
              "equivalencias": "Equivalencias"}
CUOC_CODIGO, CUOC_NOMBRE = "Código de la Ocupación", "Nombre de la Ocupación"
ONET_CODIGO, ONET_TITULO = "O*NET-SOC Code", "Title"
ONET_ARCHIVOS = {"ocupaciones": "occupation_data", "tareas": "task_statements", "zonas": "job_zones",
                 "destrezas": ("essential_skills", "transferable_skills", "skills"), "conocimientos": ("knowledge",)}

# El nivel de competencia de la CUOC y el nivel de la CINE 2011 que suele exigir (documento de la CUOC
# 2026, numeral 3.2, F-03): primer nivel, CINE 1; segundo, CINE 2 a 4; tercero, CINE 5; cuarto, CINE 6 o
# superior. La experiencia puede reemplazar la enseñanza formal (el mismo numeral).
CINE_DE_NIVEL = {1: (1, 1), 2: (2, 4), 3: (5, 5), 4: (6, 8)}


def _cuoc(ruta: Path) -> dict | None:
    hojas = xlsx_hojas(ruta)
    if not all(h in hojas for h in (CUOC_HOJAS["ocupacion"], CUOC_HOJAS["destrezas"], CUOC_HOJAS["conocimientos"], CUOC_HOJAS["nivel"])):
        return None
    ocup: dict[str, dict] = {}
    i, col = _cabecera(hojas[CUOC_HOJAS["ocupacion"]], CUOC_CODIGO, CUOC_NOMBRE)
    if i < 0:
        return None
    for f in hojas[CUOC_HOJAS["ocupacion"]][i + 1:]:
        c = _limpio(f[col[CUOC_CODIGO]] if col[CUOC_CODIGO] < len(f) else "")
        if re.fullmatch(r"\d{5}", c):
            ocup[c] = {"codigo": c, "nombre": _limpio(f[col[CUOC_NOMBRE]]), "destrezas": [], "conocimientos": [], "funciones": [],
                       "denominaciones": [], "afines": [], "nivel": None, "ciuo": None, "estandar": "cuoc"}

    def por_ocupacion(hoja: str, *cols: str):
        filas = hojas.get(hoja) or []
        k, c = _cabecera(filas, CUOC_CODIGO, *cols)
        for f in filas[k + 1:] if k >= 0 else []:
            cod = _limpio(f[c[CUOC_CODIGO]] if c[CUOC_CODIGO] < len(f) else "")
            if cod in ocup:
                yield cod, [_limpio(f[c[x]]) if c[x] < len(f) else "" for x in cols]
    for cod, (ident, nombre) in por_ocupacion(CUOC_HOJAS["destrezas"], "ID", tx('Nombre de la Destreza')):
        ocup[cod]["destrezas"].append({"id": f"D{ident}", "nombre": nombre, "tipo": "destreza"})
    for cod, (ident, nombre) in por_ocupacion(CUOC_HOJAS["conocimientos"], "ID", tx('Nombre del Conocimiento')):
        ocup[cod]["conocimientos"].append({"id": f"C{ident}", "nombre": nombre, "tipo": "conocimiento"})
    for cod, (n,) in por_ocupacion(CUOC_HOJAS["nivel"], tx('Nivel de Competencia')):
        ocup[cod]["nivel"] = int(n) if n.isdigit() else None
    for cod, (n,) in por_ocupacion(CUOC_HOJAS["funciones"], tx('Funciones de la Ocupación')):
        ocup[cod]["funciones"].append(n)
    for cod, (n,) in por_ocupacion(CUOC_HOJAS["denominaciones"], tx('Nombre de la Denominación')):
        ocup[cod]["denominaciones"].append(n)
    for cod, (a,) in por_ocupacion(CUOC_HOJAS["afines"], tx('Código de la Ocupación Afin')):
        ocup[cod]["afines"].append(a)
    for cod, (c,) in por_ocupacion(CUOC_HOJAS["equivalencias"], tx('Código CIUO-08')):
        ocup[cod]["ciuo"] = ocup[cod]["ciuo"] or c
    return {"estandar": "cuoc", "fuente": "F-03", "archivo": ruta, "ocupaciones": ocup}


# La CBO 2002 del Ministério do Trabalho e Emprego de Brasil (F-06): la ocupación con su código de seis dígitos —la
# familia, cuatro, y la ocupación, dos: 2124-05—. La descarga se procesa como llega: un archivo, o una carpeta con el de
# las ocupaciones y, si vienen, el de los sinónimos y el del perfil ocupacional con las actividades.
CBO_CODIGO = ("codigo", "codigo_cbo", "cod_ocupacao", "codigo_ocupacao", "cbo")
CBO_TITULO = ("titulo", "titulo_ocupacao_cbo", "titulo_ocupacao", "nome_ocupacao", "ocupacao")


def _codigo_cbo(v) -> str:
    d = re.sub(r"\D", "", str(v or ""))
    return f"{d[:4]}-{d[4:6]}" if len(d) == 6 else ""


def _cbo(ruta: Path) -> dict | None:
    archivos = sorted(p for p in (ruta.iterdir() if ruta.is_dir() else [ruta]) if p.is_file() and p.suffix.lower() in (".csv", ".txt", ".xlsx"))
    ocup: dict[str, dict] = {}
    for a in archivos:
        filas = filas_de(a)
        k = next((i for i, f in enumerate(filas[:10]) if {norm(x) for x in f} & set(CBO_CODIGO)), -1)
        if k < 0:
            continue
        cab = [norm(x) for x in filas[k]]
        cc = next(cab.index(c) for c in CBO_CODIGO if c in cab)
        ct = next((cab.index(c) for c in CBO_TITULO if c in cab), None)
        cd = next((cab.index(c) for c in ("descricao_sumaria", "descricao", "nome_atividade", "atividade") if c in cab), None)
        sinonimos = "sinonimo" in norm(a.stem)
        for f in filas[k + 1:]:
            c = _codigo_cbo(f[cc] if cc < len(f) else "")
            if not c:
                continue
            titulo = _limpio(f[ct]) if ct is not None and ct < len(f) else ""
            o = ocup.get(c)
            if o is None and sinonimos:
                continue
            if o is None:
                o = ocup[c] = {"codigo": c, "nombre": titulo, "destrezas": [], "conocimientos": [], "funciones": [], "denominaciones": [titulo] if titulo else [],
                               "afines": [], "nivel": None, "ciuo": None, "estandar": "cbo"}
            elif sinonimos and titulo:
                o["denominaciones"].append(titulo)
            if cd is not None and cd < len(f) and _limpio(f[cd]):
                o["funciones"].append(_limpio(f[cd]))
    return {"estandar": "cbo", "fuente": "F-06", "archivo": ruta, "ocupaciones": ocup} if ocup else None


def _onet(carpeta: Path, umbral: float | None) -> dict | None:
    archivos = {norm(p.stem): p for p in carpeta.iterdir() if p.is_file() and p.suffix.lower() in (".xlsx", ".csv", ".txt")}
    if ONET_ARCHIVOS["ocupaciones"] not in archivos:
        return None
    ocup: dict[str, dict] = {}
    filas = filas_de(archivos[ONET_ARCHIVOS["ocupaciones"]])
    i, col = _cabecera(filas, ONET_CODIGO, ONET_TITULO)
    for f in filas[i + 1:] if i >= 0 else []:
        c = _limpio(f[col[ONET_CODIGO]])
        if re.fullmatch(r"\d{2}-\d{4}\.\d{2}", c):
            ocup[c] = {"codigo": c, "nombre": _limpio(f[col[ONET_TITULO]]), "destrezas": [], "conocimientos": [], "funciones": [],
                       "denominaciones": [_limpio(f[col[ONET_TITULO]])], "afines": [], "nivel": None, "zona": None, "ciuo": None, "estandar": "onet"}
    if ONET_ARCHIVOS["tareas"] in archivos:
        filas = filas_de(archivos[ONET_ARCHIVOS["tareas"]])
        i, col = _cabecera(filas, ONET_CODIGO, "Task")
        for f in filas[i + 1:] if i >= 0 else []:
            if _limpio(f[col[ONET_CODIGO]]) in ocup:
                ocup[_limpio(f[col[ONET_CODIGO]])]["funciones"].append(_limpio(f[col["Task"]]))
    if ONET_ARCHIVOS["zonas"] in archivos:
        filas = filas_de(archivos[ONET_ARCHIVOS["zonas"]])
        i, col = _cabecera(filas, ONET_CODIGO, 'Job Zone')
        for f in filas[i + 1:] if i >= 0 else []:
            c = _limpio(f[col[ONET_CODIGO]])
            if c in ocup and _limpio(f[col["Job Zone"]]).isdigit():
                ocup[c]["zona"] = int(_limpio(f[col["Job Zone"]]))
    # La importancia de cada destreza y conocimiento (escala IM, de 1 a 5): exigible la que llega al
    # umbral que fija la organización; la que O*NET recomienda suprimir no cuenta.
    for tipo, nombres in (("destrezas", ONET_ARCHIVOS["destrezas"]), ("conocimientos", ONET_ARCHIVOS["conocimientos"])):
        for n in nombres:
            if n not in archivos:
                continue
            filas = filas_de(archivos[n])
            i, col = _cabecera(filas, ONET_CODIGO, 'Element ID', 'Element Name', 'Scale ID', 'Data Value')
            sup = (norm("Recommend Suppress") in [norm(x) for x in filas[i]]) if i >= 0 else False
            js = [norm(x) for x in filas[i]].index(norm("Recommend Suppress")) if sup else None
            for f in filas[i + 1:] if i >= 0 else []:
                c = _limpio(f[col[ONET_CODIGO]])
                if c not in ocup or _limpio(f[col["Scale ID"]]) != "IM" or (js is not None and js < len(f) and _limpio(f[js]).upper() == "Y"):
                    continue
                v = numero(f[col["Data Value"]])
                if umbral is not None and v is not None and v >= umbral:
                    ocup[c][tipo].append({"id": _limpio(f[col["Element ID"]]), "nombre": _limpio(f[col["Element Name"]]),
                                          "tipo": tipo[:-1], "importancia": v})
    return {"estandar": "onet", "fuente": "F-02", "archivo": carpeta, "ocupaciones": ocup}


def estandar(cfg: dict, no_proc: list) -> dict | None:
    """El estándar de ocupaciones que eligió la organización, desde la descarga oficial que dejó en la
    carpeta de referencia."""
    docs = cfg["_docs"]
    est = cfg.get("standard") or {}
    nombre = norm(est.get("name"))
    ruta = docs / est["file"] if est.get("file") else None
    if not nombre or not ruta:
        return None
    if not ruta.exists():
        no_proc.append({"archivo": est.get("file"), "motivo": tx('el estándar de ocupaciones de la configuración no está en la carpeta')})
        return None
    try:
        if nombre == "cuoc":
            r = _cuoc(ruta)
        elif nombre == "onet":
            r = _onet(ruta if ruta.is_dir() else ruta.parent, numero(est.get("importance_threshold")))
        elif nombre == "cbo":
            r = _cbo(ruta)
        else:
            r = None
    except (zipfile.BadZipFile, KeyError, ValueError, OSError) as e:
        no_proc.append({"archivo": est.get("file"), "motivo": tx('el estándar de ocupaciones no se pudo leer: {0}', e)})
        return None
    if not r or not r["ocupaciones"]:
        no_proc.append({"archivo": est.get("file"), "motivo": tx('no es la descarga oficial de {0}: no trae sus hojas ni sus columnas', est.get('name'))})
        return None
    return r


def codigo_ocupacion(v, nombre: str) -> str:
    s = str(v or "").strip()
    if nombre == "cuoc":
        d = re.sub(r"\D", "", s)
        return d[:5] if len(d) >= 5 else d
    if nombre == "cbo":
        return _codigo_cbo(s) or s
    m = re.search(r"\d{2}-\d{4}(\.\d{2})?", s)
    if not m:
        return s
    return m.group(0) if m.group(1) else m.group(0) + ".00"


# ================================================================ lo que no se puede pedir

def sensibles() -> dict:
    return leer_json(SENSIBLES, {}) or {}


def patrones_prohibidos(cfg: dict) -> list[dict]:
    """Lo que un perfil no puede pedir: los datos sensibles de la ley del país de la entidad, con su
    artículo, y lo que la política de selección de la organización prohíbe pedir."""
    s = sensibles()
    pais = ((cfg.get("entity") or {}).get("country") or "").upper()
    ley = (s.get("leyes") or {}).get(pais)
    out = []
    if ley:
        for cat in ley["categorias"]:
            c = (s.get("categorias") or {}).get(cat)
            if c:
                out.append({"categoria": cat, "nombre": c["nombre"], "patron": re.compile(c["patron"], re.I),
                            "fuente": f"{ley['norma']}, {ley['articulo']} ({ley['fuente']})"})
    for t in ((cfg.get("selection") or {}).get("prohibited_requirements") or []):
        t = str(t).strip()
        if not t:
            continue
        c = (s.get("politica") or {}).get(norm(t))
        patron = c["patron"] if c else r"\b" + re.escape(norm(t)).replace("_", r"[\s_]") + r"\b"
        out.append({"categoria": norm(t), "nombre": t, "patron": re.compile(patron, re.I), "fuente": tx('la política de selección de la organización')})
    return out


def _texto_plano(s: str) -> str:
    import unicodedata
    return "".join(ch for ch in unicodedata.normalize("NFD", str(s or "").lower()) if unicodedata.category(ch) != "Mn")


def prohibido(texto: str, patrones: list[dict]) -> list[dict]:
    t = _texto_plano(texto)
    return [p for p in patrones if p["patron"].search(t)]


# ================================================================ la configuración

DEFECTOS = {"overlap": {"share": 0.5}, "report": {"language": "es"}}
SEVERIDAD = {
    "requirement_not_allowed": 1, "consent_missing": 1, "retention_exceeded": 1,
    "profile_without_occupation": 2, "education_level_inconsistent": 2, "claim_without_support": 2,
    "employment_dates_differ": 2, "certification_expired": 2, "vacancy_past_target": 2,
    "vacancy_filled_late": 3, "vacancy_without_approval": 2,
    "essential_skill_missing": 3, "requirement_without_task": 3, "profiles_overlap": 3, "profile_review_overdue": 3,
    "requirement_not_evidenced": 3, "protected_data_received": 3,
    "interview_protected_question": 1, "reference_without_consent": 1, "credential_not_found": 1,
    "interview_without_guide": 2, "interview_requirement_missing": 2, "assessment_inconsistent": 2, "decision_without_record": 2,
    "reference_contradicts_cv": 2, "credential_not_verified": 2, "vacancy_single_channel": 3, "interview_off_guide": 3, "candidate_not_answered": 3,
    "salary_outside_band": 2, "pay_gap_unexplained": 2, "profile_without_band": 3, "offer_outside_band": 2, "offer_without_band": 3,
}
N.SEVERIDAD.update(SEVERIDAD)


def niveles_estudio(cfg: dict) -> dict[str, int]:
    """La equivalencia que fija la organización entre su forma de nombrar los estudios y el nivel de la
    CINE 2011 (education.levels). Sin ella, el nivel de estudios no se compara."""
    out = {}
    for k, v in ((cfg.get("education") or {}).get("levels") or {}).items():
        n = numero(v)
        if n is not None and 0 <= n <= 8:
            out[norm(k)] = int(n)
    return out


def revisar_config(cfg: dict, rol: str) -> list[str]:
    p = []
    ent = cfg.get("entity") or {}
    for k in ("name", "country"):
        if not ent.get(k):
            p.append(tx('entity.{0} vacío', k))
    p += N.revisar_pais(ent)
    for k, n in (("_docs", "documents"), ("_estado", "state")):
        if cfg.get(k) is None:
            p.append(tx('paths.{0} vacío', n))
    if cfg.get("_docs") and not cfg["_docs"].is_dir():
        p.append(tx('la carpeta de documentos {0} no existe', cfg['_docs']))
    if cfg.get("_docs") and cfg.get("_estado"):
        try:
            cfg["_estado"].resolve().relative_to(cfg["_docs"].resolve())
            p.append(tx('el estado no puede vivir dentro de la carpeta de documentos: ahí lo tomaría por un documento'))
        except ValueError:
            pass
    if not re.fullmatch(r"\d{4}-\d{2}", str(cfg.get("period") or "")):
        p.append(tx('period vacío: el periodo que se evalúa, AAAA-MM'))
    est = cfg.get("standard") or {}
    if rol == "norma":
        if norm(est.get("name")) not in ("cuoc", "onet", "cbo"):
            p.append(tx('standard.name: el estándar de ocupaciones, cuoc, onet o cbo'))
        if not est.get("file"):
            p.append(tx('standard.file: la descarga oficial del estándar en la carpeta de referencia (el Excel de los perfiles ocupacionales de la CUOC, la carpeta de O*NET o la descarga de la CBO)'))
        if norm(est.get("name")) == "onet" and numero(est.get("importance_threshold")) is None:
            p.append(tx('standard.importance_threshold: O*NET da la importancia de cada destreza de 1 a 5; desde qué valor es exigible lo fija la organización'))
    if rol == "mercedes" and N.pais_de(cfg) not in ((leer_json(NOMINA, {}) or {}).get("paises") or {}):
        p.append(tx('entity.country: Mercedes tiene hoy las reglas de la nómina de {0}', ', '.join(sorted(((leer_json(NOMINA, {}) or {}).get("paises") or {})))))
    if rol == "candido":
        sel = cfg.get("selection") or {}
        if numero((sel.get("vacancy") or {}).get("target_days")) is None:
            p.append(tx('selection.vacancy.target_days vacío: los días que da la política de selección para cubrir una vacante'))
        if numero((sel.get("data") or {}).get("retention_days")) is None:
            p.append(tx('selection.data.retention_days vacío: los días que la política conserva los datos de un candidato que no quedó en el cargo'))
    return p


def _ficha(cfg: dict, rol: str, periodo: str) -> dict:
    return leer_json(cfg["_estado"] / SUB[rol] / periodo / "ficha.json", {}) or {}


def perfiles_de(cfg: dict, periodo: str) -> tuple[list[dict], str | None]:
    """Los perfiles que dejó Norma: los del periodo o, si no hay, los del periodo anterior más cercano."""
    base = cfg["_estado"] / SUB["norma"]
    if not base.is_dir():
        return [], None
    for p in sorted((x.name for x in base.iterdir() if x.is_dir() and re.fullmatch(r"\d{4}-\d{2}", x.name) and x.name <= periodo), reverse=True):
        f = leer_json(base / p / "ficha.json", {}) or {}
        if f.get("profiles"):
            return f["profiles"], p
    return [], None


def _cita(src) -> dict | None:
    if not src:
        return None
    s = str(src)
    return {"archivo": s.split(",")[0].strip()}


def _sin_ficha(docs: Path, carpeta: str, citadas: set, aviso: str, saltar: tuple = ()) -> list[str]:
    """Los documentos de una carpeta que la ficha no cita: se le dice a quien la escribe. Una imagen
    en la carpeta de un candidato no se cita: el motor la toma por una fotografía y la excluye."""
    out = []
    citadas = {str(s).split(",")[0].strip() for s in citadas}
    base = carpeta_de(docs, carpeta)
    for p in sorted(x for x in base.rglob("*") if x.is_file() and not x.name.startswith(".")) if base.is_dir() else []:
        if p.suffix.lower() in (".csv", ".xlsx") + tuple(saltar):
            continue
        if rel(p, docs) not in citadas:
            out.append(tx('{0} no está en la ficha: {1}', rel(p, docs), aviso))
    return out


# ================================================================ Norma · los perfiles de cargo

def revisar_ficha_norma(f: dict) -> list[str]:
    p = []
    vistos = set()
    for i, x in enumerate(f.get("profiles") or []):
        for c in ("id", "title", "source"):
            if not x.get(c):
                p.append(tx('profiles[{0}]: falta {1}', i, c))
        if x.get("id") in vistos:
            p.append(tx('profiles[{0}]: el identificador {1} está repetido', i, x.get('id')))
        vistos.add(x.get("id"))
        tareas = {t.get("id") for t in x.get("tasks") or []}
        for j, r in enumerate(x.get("requirements") or []):
            if not r.get("id") or not r.get("text"):
                p.append(tx('profiles[{0}].requirements[{1}]: lleva id y text', i, j))
            for t in r.get("tasks") or []:
                if t not in tareas:
                    p.append(tx('profiles[{0}].requirements[{1}]: la tarea {2} no está entre las tareas del perfil', i, j, t))
        for c in ("next_review", "last_review"):
            if x.get(c) and not fecha(x.get(c)):
                p.append(tx('profiles[{0}]: {1} «{2}» no es una fecha', i, c, x.get(c)))
    for i, q in enumerate(f.get("questions") or []):
        if not (q.get("question") and q.get("answer")):
            p.append(tx('questions[{0}]: lleva question y answer', i))
    return p


def _palabras(s: str) -> set[str]:
    vacias = {"de", "la", "el", "los", "las", "y", "en", "con", "para", "por", "del", "a", "o", "un", "una", "e", "al", "sus", "su",
              "the", "and", "of", "to", "in", "for", "with", "da", "do", "das", "dos", "em", "com"}
    return {w for w in re.findall(r"[a-z0-9]+", _texto_plano(s)) if len(w) > 2 and w not in vacias}


def _cubre(req: dict, elemento: dict) -> bool:
    """Un requisito cubre una destreza o un conocimiento del estándar si el agente lo ató a ella
    (`element`, por su identificador o su nombre) o si lo nombra igual."""
    e = norm(req.get("element"))
    if e and e in (norm(elemento["id"]), norm(elemento["nombre"])):
        return True
    return norm(elemento["nombre"]) in norm(req.get("text"))


def bandas(cfg: dict, no_proc: list) -> tuple[dict, Path | None]:
    """Las bandas salariales de la organización, en `70-compensacion/bandas.*`: perfil, mínimo y máximo."""
    docs = cfg["_docs"]
    t = leer_tabla(docs, "70-compensacion", ("bandas", "bands", "faixas"), ["perfil", "minimo", "maximo"], [], {
        "perfil": ["perfil", "id_perfil", "cargo", "profile"], "minimo": ["minimo", "min", "desde", "minimum"],
        "maximo": ["maximo", "max", "hasta", "maximum"]}, (cfg.get("columns") or {}).get("bands"), no_proc, tx('las bandas salariales'))
    out = {}
    for x in t.filas if t else []:
        lo, hi = numero(x["minimo"]), numero(x["maximo"])
        if lo is not None and hi is not None:
            out[x["perfil"]] = {"minimo": lo, "maximo": hi, "cita": t.cita(x, docs)}
    return out, (t.ruta if t else None)


def compensacion(cfg: dict, no_proc: list) -> tuple[dict, list]:
    """Los salarios contra su banda y entre pares (salary-bands). Cada persona por su código, nunca por
    su nombre ni por un atributo personal: la equidad se mide entre quienes tienen el mismo perfil, y una
    diferencia mayor que `compensation.gap_pct` sin una justificación registrada es una señal."""
    docs = cfg["_docs"]
    al: list[dict] = []
    banda, _ = bandas(cfg, no_proc)
    gap = numero((cfg.get("compensation") or {}).get("gap_pct"))
    t = leer_tabla(docs, "70-compensacion", ("salarios", "salaries", "salarios-por-cargo"), ["persona", "perfil", "salario"], ["justificacion"], {
        "persona": ["persona", "codigo", "empleado", "id"], "perfil": ["perfil", "id_perfil", "cargo"], "salario": ["salario", "salary", "basico"],
        "justificacion": ["justificacion", "motivo", "razon", "justification"]}, (cfg.get("columns") or {}).get("salaries"), no_proc, tx('los salarios'))
    por_perfil: dict[str, list] = {}
    filas = []
    for x in t.filas if t else []:
        v = numero(x["salario"])
        if v is None:
            continue
        b = banda.get(x["perfil"])
        cita = t.cita(x, docs)
        fila = {"persona": x["persona"], "perfil": x["perfil"], "salario": v, "minimo": b["minimo"] if b else None,
                "maximo": b["maximo"] if b else None, "en_banda": (b["minimo"] <= v <= b["maximo"]) if b else None}
        filas.append(fila)
        por_perfil.setdefault(x["perfil"], []).append((x, v, cita))
        if b and not fila["en_banda"]:
            lado = tx('debajo del mínimo') if v < b["minimo"] else tx('encima del máximo')
            al.append(alerta("salary_outside_band", tx('{0} · {1}: el salario está {2} de su banda', x['persona'], x['perfil'], lado), [cita, b["cita"]],
                             monto=v, clave=f"banda:{N.norm(x['persona'])}"))
    if t and banda is not None:
        for pid in sorted(por_perfil):
            if pid not in banda:
                al.append(alerta("profile_without_band", tx('{0}: {1} persona{2} en un perfil sin banda salarial', pid, len(por_perfil[pid]), 's' if len(por_perfil[pid]) != 1 else ''),
                                 [c for _, _, c in por_perfil[pid]][:3], clave=f"sinbanda:{N.norm(pid)}"))
    if gap:
        for pid, xs in sorted(por_perfil.items()):
            if len(xs) < 2:
                continue
            lo, hi = min(xs, key=lambda z: z[1]), max(xs, key=lambda z: z[1])
            if lo[1] > 0 and (hi[1] - lo[1]) / lo[1] * 100 > gap and not (lo[0].get("justificacion") or hi[0].get("justificacion")):
                al.append(alerta("pay_gap_unexplained", tx('{0}: entre {1} y {2} hay {3} % de diferencia en el mismo perfil, más que el {4:g} % de la política, y ninguna justificación registrada', pid, lo[0]['persona'], hi[0]['persona'], round((hi[1] - lo[1]) / lo[1] * 100, 1), gap),
                                 [lo[2], hi[2]], clave=f"brecha:{N.norm(pid)}"))
    return {"personas": filas, "bandas": len(banda), "gap_pct": gap}, al


def ofertas(cfg: dict, vac: dict, no_proc: list) -> tuple[dict, list]:
    """Cada oferta contra la banda del perfil de su vacante (offer-record), en `60-evaluacion/ofertas.*`. Una
    oferta fuera de la banda necesita la aprobación de la excepción, registrada en la misma fila."""
    docs = cfg["_docs"]
    al: list[dict] = []
    banda, _ = bandas(cfg, [])
    t = leer_tabla(docs, "60-evaluacion", ("ofertas", "offers", "propostas"), ["vacante", "candidato", "salario"], ["fecha", "aprobacion_excepcion"], {
        "aprobacion_excepcion": ["aprobacion_excepcion", "excepcion", "aprobacion", "exception_approval"]},
        (cfg.get("columns") or {}).get("offers"), no_proc, tx('las ofertas'))
    filas = []
    for x in t.filas if t else []:
        v = numero(x["salario"])
        pid = (vac.get(x["vacante"]) or {}).get("perfil") or ""
        b = banda.get(pid)
        cita = t.cita(x, docs)
        fila = {"vacante": x["vacante"], "candidato": x["candidato"], "perfil": pid or None, "salario": v,
                "minimo": b["minimo"] if b else None, "maximo": b["maximo"] if b else None,
                "en_banda": (b["minimo"] <= v <= b["maximo"]) if b and v is not None else None, "excepcion": bool(x.get("aprobacion_excepcion"))}
        filas.append(fila)
        if not b:
            al.append(alerta("offer_without_band", tx('{0} · {1}: la oferta no tiene contra qué banda compararse (perfil {2})', x['vacante'], x['candidato'], pid or tx('sin perfil')),
                             cita, clave=f"oferta_sin_banda:{N.norm(x['candidato'])}"))
        elif v is not None and fila["en_banda"] is False and not fila["excepcion"]:
            al.append(alerta("offer_outside_band", tx('{0} · {1}: la oferta está fuera de la banda del perfil {2} y no registra la aprobación de la excepción', x['vacante'], x['candidato'], pid), [cita, b["cita"]], monto=v, clave=f"oferta:{N.norm(x['candidato'])}"))
    return {"ofertas": filas}, al


def norma(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _pais(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "norma", periodo)
    problemas = revisar_ficha_norma(ficha)
    al: list[dict] = []
    no_proc: list[dict] = []
    est = estandar(cfg, no_proc)
    nombre_est = norm((cfg.get("standard") or {}).get("name"))
    prohib = patrones_prohibidos(cfg)
    niveles = niveles_estudio(cfg)
    meses = numero((cfg.get("profiles") or {}).get("review_months"))
    citadas = {str(x.get("source")) for x in ficha.get("profiles") or []} | {str(s) for s in ficha.get("reviewed") or []}
    problemas += _sin_ficha(docs, "10-perfiles", citadas, tx('es un perfil de cargo; corre roles-scan'))
    if not (cfg.get("standard") or {}).get("file"):
        no_proc.append({"archivo": "00-referencia", "motivo": tx('sin el estándar de ocupaciones en la configuración, ningún perfil se compara con su ocupación')})

    perfiles = []
    for x in ficha.get("profiles") or []:
        pid, cita = x.get("id"), _cita(x.get("source"))
        nom = f"{pid} · {x.get('title')}"
        occ = x.get("occupation") or {}
        codigo = codigo_ocupacion(occ.get("code"), nombre_est) if occ.get("code") else ""
        o = (est or {}).get("ocupaciones", {}).get(codigo) if est else None
        reqs = x.get("requirements") or []
        tareas = {t.get("id") for t in x.get("tasks") or []}
        fila = {"id": pid, "titulo": x.get("title"), "ocupacion": codigo or None, "ocupacion_nombre": o["nombre"] if o else None,
                "requisitos": len(reqs), "tareas": len(tareas), "nivel": o.get("nivel") if o else None,
                "estudios": (x.get("education") or {}).get("label"), "faltan": [], "fuera": [], "revision": None,
                "elementos": [], "fuente": x.get("source")}
        # 1 · La ocupación.
        if not codigo:
            al.append(alerta("profile_without_occupation", tx('{0}: el perfil no tiene un código de ocupación que lo ate a un estándar', nom), cita,
                             clave=f"ocupacion:{pid}"))
        elif est and not o:
            al.append(alerta("profile_without_occupation", tx('{0}: el código {1} no está en {2}', nom, codigo, est['estandar'].upper()), cita,
                             clave=f"ocupacion:{pid}"))
        # 2 · Las destrezas y los conocimientos de la ocupación que el perfil no recoge.
        if o:
            na = {norm(n.get("element")) for n in x.get("not_applicable") or [] if n.get("reason")}
            for e in o["destrezas"] + o["conocimientos"]:
                cubierto = any(_cubre(r, e) for r in reqs)
                fila["elementos"].append({"id": e["id"], "nombre": e["nombre"], "tipo": e["tipo"], "cubierto": cubierto,
                                          "no_aplica": norm(e["nombre"]) in na or norm(e["id"]) in na})
                if not cubierto and norm(e["nombre"]) not in na and norm(e["id"]) not in na:
                    fila["faltan"].append(e["nombre"])
                    al.append(alerta("essential_skill_missing", tx('{0}: «{1}» ({2} de la ocupación {3} en {4}) no está en el perfil, ni el perfil dice por qué no aplica', nom, e['nombre'], e['tipo'], codigo, est['estandar'].upper()), cita,
                                     clave=f"elemento:{pid}:{norm(e['id'])}"))
        # 3 · Los requisitos sin tarea.
        for r in reqs:
            if not [t for t in r.get("tasks") or [] if t in tareas]:
                al.append(alerta("requirement_without_task", tx('{0}: el requisito {1} «{2}» no se apoya en ninguna tarea del perfil', nom, r.get('id'), r.get('text')),
                                 _cita(r.get("source")) or cita, clave=f"tarea:{pid}:{r.get('id')}"))
        # 4 · Lo que no se puede pedir.
        for r in reqs:
            for pr in prohibido(r.get("text"), prohib):
                fila["fuera"].append(r.get("id"))
                al.append(alerta("requirement_not_allowed", tx('{0}: el requisito {1} «{2}» pide {3}, que no se puede pedir según {4}', nom, r.get('id'), r.get('text'), pr['nombre'].lower(), pr['fuente']), _cita(r.get("source")) or cita,
                                 clave=f"prohibido:{pid}:{r.get('id')}:{pr['categoria']}"))
        # 5 · El nivel de estudios contra el nivel de competencia de la ocupación (CUOC).
        ed = x.get("education") or {}
        if o and est["estandar"] == "cuoc" and o.get("nivel") in CINE_DE_NIVEL and ed.get("label"):
            pedido = niveles.get(norm(ed["label"]))
            lo, hi = CINE_DE_NIVEL[o["nivel"]]
            if pedido is None:
                no_proc.append({"archivo": x.get("source") or pid, "motivo": tx('{0}: el nivel de estudios «{1}» no está en la equivalencia de la organización (education.levels); sin ella no se compara con el nivel de competencia de la ocupación', pid, ed['label'])})
            elif pedido > hi or (pedido < lo and not x.get("experience_alternative")):
                sentido = "más" if pedido > hi else "menos"
                al.append(alerta("education_level_inconsistent", tx('{0}: pide «{1}» (CINE {2}); la ocupación {3} es de nivel de competencia {4}, que suele exigir CINE {5}{6} (CUOC 2026, numeral 3.2): pide {7} de lo que la ocupación exige', nom, ed['label'], pedido, codigo, o['nivel'], lo, '' if lo == hi else ' a ' + str(hi), sentido), _cita(ed.get("source")) or cita, clave=f"estudios:{pid}"))
        # 7 · La revisión del perfil.
        prox = fecha(x.get("next_review"))
        if not prox and fecha(x.get("last_review")) and meses:
            u = fecha(x.get("last_review"))
            m = u.month - 1 + int(meses)
            prox = dt.date(u.year + m // 12, m % 12 + 1, min(u.day, 28))
        fila["revision"] = iso(prox)
        if prox and prox < hoy:
            al.append(alerta("profile_review_overdue", tx('{0}: tocaba revisarlo el {1}', nom, iso(prox)), cita, dias=(hoy - prox).days, clave=f"revision:{pid}"))
        perfiles.append(fila)

    # 6 · Los perfiles que se solapan: la misma ocupación y la mayor parte de los requisitos.
    umbral = numero((cfg.get("overlap") or {}).get("share"))
    umbral = DEFECTOS["overlap"]["share"] if umbral is None else umbral
    pf = ficha.get("profiles") or []
    solapes = []
    for i in range(len(pf)):
        for j in range(i + 1, len(pf)):
            a, b = pf[i], pf[j]
            ca = codigo_ocupacion((a.get("occupation") or {}).get("code"), nombre_est)
            cb = codigo_ocupacion((b.get("occupation") or {}).get("code"), nombre_est)
            if not ca or ca != cb:
                continue
            ra = {frozenset(_palabras(r.get("text"))) for r in a.get("requirements") or []}
            rb = {frozenset(_palabras(r.get("text"))) for r in b.get("requirements") or []}
            if not ra or not rb:
                continue
            comun = len(ra & rb) / min(len(ra), len(rb))
            if comun > umbral:
                solapes.append({"a": a.get("id"), "b": b.get("id"), "ocupacion": ca, "comun": round(comun, 2)})
                al.append(alerta("profiles_overlap", tx('{0} · {1} y {2} · {3}: la misma ocupación {4} y {5} % de los requisitos en común', a.get('id'), a.get('title'), b.get('id'), b.get('title'), ca, round(comun * 100)), [_cita(a.get("source")), _cita(b.get("source"))],
                                 clave=f"solape:{a.get('id')}:{b.get('id')}"))
    # Las ocupaciones del estándar que la organización no tiene perfiladas, entre las afines a las suyas.
    sin_perfil = []
    if est:
        tiene = {p["ocupacion"] for p in perfiles if p["ocupacion"]}
        for c in sorted(tiene):
            o = est["ocupaciones"].get(c)
            for af in (o or {}).get("afines") or []:
                if af not in tiene and af in est["ocupaciones"] and af not in [s["codigo"] for s in sin_perfil]:
                    sin_perfil.append({"codigo": af, "nombre": est["ocupaciones"][af]["nombre"], "afin_a": c})

    fuentes = [est["fuente"]] if est else []
    ley = (sensibles().get("leyes") or {}).get(((cfg.get("entity") or {}).get("country") or "").upper())
    if ley and any(a["signal"] == "requirement_not_allowed" for a in al):
        fuentes.append(ley["fuente"])
    comp, al_comp = compensacion(cfg, no_proc)
    al += al_comp
    partes = {
        "salary-check": comp,
        "roles-scan": {"perfiles": len(perfiles), "estandar": est["estandar"] if est else None,
                       "ocupaciones": len(est["ocupaciones"]) if est else 0, "fuentes": fuentes},
        "profile-check": {"perfiles": perfiles, "fuentes": fuentes},
        "profile-language": {"perfiles": [{"id": p["id"], "titulo": p["titulo"], "fuera": p["fuera"]} for p in perfiles],
                             "reglas": [{"nombre": p["nombre"], "fuente": p["fuente"]} for p in prohib], "fuentes": [ley["fuente"]] if ley else []},
        "profile-map": {"perfiles": perfiles, "solapes": solapes, "sin_perfil": sin_perfil[:30], "fuentes": fuentes},
        "profile-build": {"estandar": est["estandar"] if est else None, "fuentes": fuentes},
    }
    vence = sorted(({"fecha": p["revision"], "que": tx('{0} · revisión del perfil', p['id']), "caso": p["id"], "estado": "pendiente", "comando": "profile-check"}
                    for p in perfiles if p["revision"] and 0 <= (fecha(p["revision"]) - hoy).days <= 30), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "norma", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas,
            "preguntas": ficha.get("questions") or [], "vence": vence}


def ocupacion(cfg: dict, codigo: str) -> dict:
    """Una ocupación del estándar, para armar un perfil nuevo (profile-build): su descripción, sus
    funciones, sus destrezas y conocimientos y su nivel. El agente propone; la persona decide."""
    no_proc: list = []
    est = estandar(cfg, no_proc)
    if not est:
        return {"ok": False, "motivo": (no_proc[0]["motivo"] if no_proc else tx('falta el estándar de ocupaciones en la configuración'))}
    c = codigo_ocupacion(codigo, est["estandar"])
    o = est["ocupaciones"].get(c)
    if not o:
        return {"ok": False, "motivo": tx('el código {0} no está en {1}', c, est['estandar'].upper())}
    out = {"ok": True, "estandar": est["estandar"], "fuente": est["fuente"], **{k: v for k, v in o.items() if k != "estandar"}}
    if est["estandar"] == "cuoc" and o.get("nivel") in CINE_DE_NIVEL:
        out["cine"] = list(CINE_DE_NIVEL[o["nivel"]])
    return out


# ================================================================ Cándido · la selección

NEGADA = ("no", "nao", "n", "negada", "negado", "rechazada", "revocada", "revogado", "revogada", "false", "0",
          "pendente", "pendiente", "ausente", "pendente_ausente", "pendiente_ausente", "sem_autorizacao", "sin_autorizacion")
# Las plantillas de la fase 3 de Brasil traen las columnas en portugués (vaga_id, data_abertura…).
ALIAS_VACANTES = {"vacante": ["vacante", "id", "codigo", "id_vacante", "requisicion", "vacancy", "job_id", "requisition_id", "vaga_id", "id_vaga", "vaga"],
                  "perfil": ["perfil", "id_perfil", "perfil_de_cargo", "cargo", "profile", "job_profile", "codigo_cbo", "perfil_arquivo"],
                  "apertura": ["apertura", "fecha_apertura", "abierta_el", "fecha_de_apertura", "opened", "open_date", "posted_date", "data_abertura"],
                  "cierre": ["cierre", "fecha_cierre", "cubierta_el", "fecha_de_cierre", "closed", "close_date", "filled_date", "data_fechamento"],
                  "estado": ["estado", "status"], "plazo_dias": ["plazo_dias", "plazo", "prazo_dias", "prazo", "dias_objetivo", "target_days"],
                  "responsable": ["responsable", "responsavel", "reclutador", "recrutador", "recruiter", "owner"],
                  "aprobaciones": ["aprobado_por", "aprobaciones", "aprobadores", "aprobador", "aprovador", "aprovado_por", "aprovacoes", "aprovadores", "approved_by", "approvals"]}
ALIAS_AUTORIZACIONES = {"candidato": ["candidato", "id_candidato", "candidato_id", "titular", "candidate", "candidate_id", "id"],
                        "fecha": ["fecha", "fecha_autorizacion", "otorgada_el", "date", "consent_date", "data_autorizacao", "data_consentimento"],
                        "finalidad": ["finalidad", "proposito", "purpose", "finalidade", "finalidade_autorizada"], "fuente": ["fuente", "soporte", "documento", "source"],
                        # Si el registro dice que el titular no autorizó, esa fila no es una autorización.
                        "otorgada": ["autorizado", "consentimiento", "consentimento", "consentimento_tratamento", "status_consentimento_lgpd",
                                     "status_consentimento", "estado_consentimiento", "consent_given", "consent_status", "otorgada"]}
ALIAS_ATS = {"candidato": ["candidato", "id_candidato", "candidato_id", "candidate", "candidate_id", "id", "candidate_code", "application_id"],
             "vacante": ["vacante", "id_vacante", "requisicion", "vacancy", "job_id", "requisition_id", "vaga_id", "id_vaga"],
             "fecha": ["fecha", "fecha_postulacion", "postulacion", "aplicacion", "applied", "application_date", "applied_date", "data_candidatura"],
             "estado": ["estado", "etapa", "etapa_atual", "status", "stage", "current_stage", "outcome"],
             "fecha_estado": ["fecha_estado", "ultima_actividad", "actualizado", "last_activity", "status_date", "updated", "stage_entry_date", "data_ultima_movimentacao", "data_etapa", "ultima_atualizacao"]}
ALIAS_BASE = {"persona": ["persona", "id", "id_persona", "colaborador", "candidato", "person_id"],
              "ocupacion": ["ocupacion", "codigo_ocupacion", "cuoc", "occupation", "onet_soc"],
              "cargo": ["cargo", "cargo_actual", "title", "job_title"], "area": ["area", "dependencia", "department"]}
TERMINADO = ("no_seleccionado", "rechazado", "descartado", "retirado", "desistio", "cerrado", "declinado", "not_selected", "rejected",
             "withdrawn", "closed", "declined", "reprovado", "nao_selecionado", "desistiu", "desistente", "recusado")
CONTRATADO = ("contratado", "seleccionado", "vinculado", "ingreso", "hired", "selected")
IMAGEN = (".jpg", ".jpeg", ".png", ".heic", ".webp", ".gif", ".bmp")
# Lo que llega de un candidato y no se trata: la ficha registra solo su tipo, de esta lista, y dónde.
PROTEGIDOS = ("fotografia", "edad", "fecha_de_nacimiento", "sexo", "estado_civil", "origen", "religion", "salud",
              "documento_de_identidad")


def revisar_ficha_candido(f: dict) -> list[str]:
    p = []
    for i, c in enumerate(f.get("candidates") or []):
        for k in ("id", "vacancy"):
            if not c.get(k):
                p.append(tx('candidates[{0}]: falta {1}', i, k))
        for j, k in enumerate(c.get("claims") or []):
            if k.get("type") not in ("titulo", "certificacion", "empleo"):
                p.append(tx('candidates[{0}].claims[{1}]: type es titulo, certificacion o empleo', i, j))
            for d in ("from", "to", "support_from", "support_to", "expires"):
                if k.get(d) and not _mes(k.get(d)):
                    p.append(tx('candidates[{0}].claims[{1}]: {2} «{3}» no es una fecha', i, j, d, k.get(d)))
        for j, e in enumerate(c.get("evidence") or []):
            if not (e.get("requirement") and e.get("source")):
                p.append(tx('candidates[{0}].evidence[{1}]: lleva requirement y source', i, j))
        # Lo que no se debe tratar no lleva su valor: solo qué tipo de dato llegó y dónde.
        for j, x in enumerate(c.get("protected") or []):
            if set(x) - {"type", "source"}:
                p.append(tx('candidates[{0}].protected[{1}]: solo type y source; el dato no se copia a la ficha', i, j))
            if norm(x.get("type")) not in PROTEGIDOS:
                p.append(tx('candidates[{0}].protected[{1}]: el tipo «{2}» no es uno de {3}', i, j, x.get('type'), ', '.join(PROTEGIDOS)))
    for i, q in enumerate(f.get("questions") or []):
        if not (q.get("question") and q.get("answer")):
            p.append(tx('questions[{0}]: lleva question y answer', i))
    return p


def _mes(v) -> tuple[int, int] | None:
    """Una fecha al mes: la hoja de vida dice «marzo de 2019» y el certificado, el día."""
    d = fecha(v)
    if d:
        return (d.year, d.month)
    m = re.fullmatch(r"\s*(\d{4})[-/](\d{1,2})\s*", str(v or ""))
    if m and 1 <= int(m[2]) <= 12:
        return (int(m[1]), int(m[2]))
    m = re.fullmatch(r"\s*(\d{1,2})[-/](\d{4})\s*", str(v or ""))
    if m and 1 <= int(m[1]) <= 12:
        return (int(m[2]), int(m[1]))
    return None


def _nmes(m: tuple[int, int] | None) -> str:
    return f"{m[0]}-{m[1]:02d}" if m else "—"


def evaluacion(cfg: dict, hoy: dt.date, vac: dict, ats: dict, perfil: dict, no_proc: list) -> tuple[dict, list]:
    """La evaluación de los candidatos, igual para todos (selection-check), en `60-evaluacion/`:
    la guía de entrevista de cada vacante, definida antes, y lo que se registró en cada entrevista; las
    pruebas con su umbral; las verificaciones de títulos en los registros públicos; las referencias
    laborales con su autorización; la decisión de cada vacante y la respuesta a cada candidato.
    Ninguna fila da un puntaje ni ordena candidatos: el motor compara cada proceso contra sí mismo."""
    docs = cfg["_docs"]
    cols = cfg.get("columns") or {}
    sel = cfg.get("selection") or {}
    al: list[dict] = []
    prohibidos = patrones_prohibidos(cfg)
    out = {"guias": 0, "entrevistas": 0, "pruebas": 0, "verificaciones": 0, "referencias": 0, "decisiones": 0, "por_vacante": []}
    # Los canales donde se publicó cada vacante (sourcing-channels).
    minimo = numero((sel.get("vacancy") or {}).get("min_channels"))
    tp = leer_tabla(docs, "60-evaluacion", ("publicaciones", "canales"), ["vacante", "canal"], ["fecha"], {}, cols.get("postings"), no_proc, tx('las publicaciones'))
    canales: dict[str, set] = {}
    for x in tp.filas if tp else []:
        canales.setdefault(x["vacante"], set()).add(norm(x["canal"]))
    if tp and minimo:
        for vid, v in sorted(vac.items()):
            n = len(canales.get(vid, set()))
            if n < minimo:
                al.append(alerta("vacancy_single_channel", tx('{0}: se publicó en {1} canal{2} y la política pide {3}', vid, n, '' if n == 1 else 'es', int(minimo)),
                                 {"archivo": rel(tp.ruta, docs)}, clave=f"canales:{norm(vid)}"))
    # La guía de entrevista y las entrevistas (structured-interview).
    tg = leer_tabla(docs, "60-evaluacion", ("guia",), ["vacante", "requisito", "pregunta"], ["evidencia_esperada"], {}, cols.get("interview_guide"), no_proc, tx('la guía de entrevista'))
    te = leer_tabla(docs, "60-evaluacion", ("entrevistas",), ["candidato", "vacante", "pregunta"], ["requisito", "evidencia", "fecha", "entrevistador"], {}, cols.get("interviews"), no_proc, tx('las entrevistas'))
    guia: dict[str, dict] = {}
    for x in tg.filas if tg else []:
        guia.setdefault(x["vacante"], {})[norm(x["pregunta"])] = x
        for pr in prohibido(x["pregunta"], prohibidos):
            al.append(alerta("interview_protected_question", tx('{0}: la guía pregunta por {1} («{2}»); {3}', x['vacante'], pr['nombre'], x['pregunta'], pr['fuente']),
                             tg.cita(x, docs), clave=f"guia:{norm(x['vacante'])}:{pr['categoria']}"))
    out["guias"] = len(guia)
    por_cand: dict[tuple, list] = {}
    for x in te.filas if te else []:
        por_cand.setdefault((x["candidato"], x["vacante"]), []).append(x)
    out["entrevistas"] = len(por_cand)
    sin_guia = set()
    for (cid, vid), xs in sorted(por_cand.items()):
        g = guia.get(vid)
        if not g:
            if vid not in sin_guia:
                sin_guia.add(vid)
                al.append(alerta("interview_without_guide", tx('{0}: hay entrevistas registradas y ninguna guía con las preguntas definidas antes', vid),
                                 te.cita(xs[0], docs), clave=f"singuia:{norm(vid)}"))
            continue
        fuera = [x for x in xs if norm(x["pregunta"]) not in g]
        for x in fuera:
            for pr in prohibido(x["pregunta"], prohibidos):
                al.append(alerta("interview_protected_question", tx('{0}: en la entrevista de {1} se preguntó por {2} («{3}»); {4}', cid, vid, pr['nombre'], x['pregunta'], pr['fuente']),
                                 te.cita(x, docs), clave=f"entrevista:{cid}:{pr['categoria']}"))
        if [x for x in fuera if not prohibido(x["pregunta"], prohibidos)]:
            al.append(alerta("interview_off_guide", tx('{0}: la entrevista de {1} tiene {2} pregunta{3} fuera de la guía', cid, vid, len(fuera), '' if len(fuera) == 1 else 's'),
                             [te.cita(x, docs) for x in fuera], clave=f"fueraguia:{cid}:{norm(vid)}"))
        respondidas = {norm(x["pregunta"]) for x in xs if (x.get("evidencia") or "").strip()}
        reqs = {}
        for q, x in g.items():
            reqs.setdefault(x["requisito"], []).append(q)
        esenciales = {r.get("id") for r in ((perfil.get((vac.get(vid) or {}).get("perfil")) or {}).get("requirements") or []) if r.get("essential")}
        for req, qs in sorted(reqs.items()):
            if (not esenciales or req in esenciales) and not (set(qs) & respondidas):
                al.append(alerta("interview_requirement_missing", tx('{0}: la entrevista de {1} no registra evidencia para el requisito {2}', cid, vid, req),
                                 te.cita(xs[0], docs), clave=f"entrevistareq:{cid}:{norm(req)}"))
    # Las pruebas (assessment-record): la misma prueba y el mismo umbral para todos los de una vacante.
    tq = leer_tabla(docs, "60-evaluacion", ("pruebas",), ["candidato", "vacante", "prueba"], ["resultado", "umbral", "fecha"], {}, cols.get("assessments"), no_proc, tx('las pruebas'))
    pruebas: dict[str, list] = {}
    for x in tq.filas if tq else []:
        pruebas.setdefault(x["vacante"], []).append(x)
    out["pruebas"] = sum(len(v) for v in pruebas.values())
    for vid, xs in sorted(pruebas.items()):
        tipos = {norm(x["prueba"]) for x in xs}
        umbrales = {numero(x.get("umbral")) for x in xs if numero(x.get("umbral")) is not None}
        if len(tipos) > 1 or len(umbrales) > 1:
            al.append(alerta("assessment_inconsistent", tx('{0}: los candidatos no presentaron la misma prueba con el mismo umbral ({1} prueba{2}, {3} umbral{4})', vid, len(tipos), '' if len(tipos) == 1 else 's', len(umbrales), '' if len(umbrales) == 1 else 'es'),
                             [tq.cita(x, docs) for x in xs], clave=f"prueba:{norm(vid)}"))
    # Las verificaciones en los registros públicos (credential-verification).
    tv = leer_tabla(docs, "60-evaluacion", ("verificaciones",), ["candidato", "titulo", "resultado"], ["registro", "fecha"], {}, cols.get("verifications"), no_proc, tx('las verificaciones'))
    verificados = set()
    for x in tv.filas if tv else []:
        verificados.add(x["candidato"])
        r = norm(x["resultado"])
        if not (r.startswith("verificad") or r.startswith("valid") or r.startswith("encontrad") or r in ("si", "ok", "found", "verified")):
            al.append(alerta("credential_not_found", tx('{0}: «{1}» en {2}: {3}', x['candidato'], x['titulo'], x.get('registro') or tx('el registro'), x['resultado']),
                             tv.cita(x, docs), clave=f"titulo:{x['candidato']}:{norm(x['titulo'])}"))
    finalistas = {cid for cid, a in ats.items() if norm(a.get("estado")).startswith(("finalista", "oferta", "finalist", "offer") + CONTRATADO)}
    if tv is not None:
        for cid in sorted(finalistas - verificados):
            al.append(alerta("credential_not_verified", tx('{0}: llegó a {1} sin ningún título verificado en un registro público', cid, ats[cid]['estado']),
                             ats[cid]["cita"], clave=f"sinverificar:{cid}"))
    out["verificaciones"] = len(tv.filas) if tv else 0
    # Las referencias laborales (reference-check).
    tr_ = leer_tabla(docs, "60-evaluacion", ("referencias",), ["candidato", "referente"], ["autorizada", "fecha", "contradice", "empresa"], {}, cols.get("references"), no_proc, tx('las referencias'))
    for x in tr_.filas if tr_ else []:
        if norm(x.get("autorizada") or "") not in ("si", "s", "yes", "true", "1", "autorizada", "x"):
            al.append(alerta("reference_without_consent", tx('{0}: se consultó la referencia de {1} sin la autorización del candidato registrada', x['candidato'], x['referente']),
                             tr_.cita(x, docs), clave=f"referencia:{x['candidato']}:{norm(x['referente'])}"))
        if norm(x.get("contradice") or "") in ("si", "s", "yes", "true", "1", "x"):
            al.append(alerta("reference_contradicts_cv", tx('{0}: la referencia de {1} contradice la hoja de vida', x['candidato'], x['referente']),
                             tr_.cita(x, docs), clave=f"contradice:{x['candidato']}:{norm(x['referente'])}"))
    out["referencias"] = len(tr_.filas) if tr_ else 0
    # La decisión y la respuesta a cada candidato (selection-decision).
    td = leer_tabla(docs, "60-evaluacion", ("decisiones",), ["vacante", "decide"], ["candidato", "fecha", "evidencia"], {}, cols.get("decisions"), no_proc, tx('las decisiones'))
    decididas = {x["vacante"]: x for x in (td.filas if td else []) if (x.get("decide") or "").strip()}
    out["decisiones"] = len(decididas)
    respuesta = numero(sel.get("answer_days"))
    if td is not None:
        for vid, v in sorted(vac.items()):
            ci = fecha(v.get("cierre"))
            if not ci:
                continue
            if vid not in decididas:
                al.append(alerta("decision_without_record", tx('{0}: se cerró el {1} y no hay registro de quién decidió ni con qué evidencia', vid, iso(ci)),
                                 {"archivo": rel(td.ruta, docs)}, clave=f"decision:{norm(vid)}"))
            if respuesta is not None and (hoy - ci).days > respuesta:
                for cid, a in sorted(ats.items()):
                    est = norm(a.get("estado"))
                    if a.get("vacante") == vid and not est.startswith(TERMINADO + CONTRATADO):
                        al.append(alerta("candidate_not_answered", tx('{0}: la vacante {1} se cerró el {2} y su postulación sigue en «{3}»', cid, vid, iso(ci), a.get('estado')),
                                         a["cita"], dias=(hoy - ci).days - int(respuesta), clave=f"respuesta:{cid}"))
    for vid in sorted(set(guia) | {v for _c, v in por_cand} | set(pruebas)):
        out["por_vacante"].append({"vacante": vid, "preguntas_en_la_guia": len(guia.get(vid, {})),
                                   "entrevistados": len({c for c, v in por_cand if v == vid}), "pruebas": len(pruebas.get(vid, [])),
                                   "canales": len(canales.get(vid, set())), "decision": bool(decididas.get(vid))})
    return out, al


def candido(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _pais(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "candido", periodo)
    problemas = revisar_ficha_candido(ficha)
    al: list[dict] = []
    no_proc: list[dict] = []
    cols = cfg.get("columns") or {}
    sel = cfg.get("selection") or {}
    perfiles, de_periodo = perfiles_de(cfg, periodo)
    perfil = {p.get("id"): p for p in perfiles}
    # El registro de vacantes puede nombrar el perfil por su archivo (requerimiento 6.16): «perfil_analista-sistemas.docx».
    for p_ in perfiles:
        src = str(p_.get("source") or "").split(",")[0].strip()
        if src:
            for k in (Path(src).name, Path(src).stem, src):
                perfil.setdefault(k, p_)
    citadas = {str(k.get(c)) for x in ficha.get("candidates") or [] for k in x.get("claims") or [] for c in ("cv_source", "support")}
    citadas |= {str(x.get("cv")) for x in ficha.get("candidates") or []} | {str(e.get("source")) for x in ficha.get("candidates") or [] for e in x.get("evidence") or []}
    citadas |= {str(x.get("source")) for c in ficha.get("candidates") or [] for x in c.get("protected") or []}
    problemas += _sin_ficha(docs, "30-candidatos", citadas, tx('es una hoja de vida o un soporte; corre talent-scan'), IMAGEN)
    # Un soporte o una evidencia que cita un archivo que no está en la carpeta: el agente lo nombró sin
    # haberlo visto (CHRO-12). Se corrige en la ficha antes de reportar; el motor no lo da por soportado.
    def _no_esta(v) -> bool:
        f_ = str(v or "").split(",")[0].strip()
        return bool(f_) and not (docs / f_).is_file()
    for i, c in enumerate(ficha.get("candidates") or []):
        for j, k in enumerate(c.get("claims") or []):
            if _no_esta(k.get("support")):
                problemas.append(tx('candidates[{0}].claims[{1}]: el soporte «{2}» no está en la carpeta del candidato; si no llegó, va null', i, j, k['support']))
        for j, e in enumerate(c.get("evidence") or []):
            if _no_esta(e.get("source")):
                problemas.append(tx('candidates[{0}].evidence[{1}]: «{2}» no está en la carpeta del candidato; la evidencia se cita donde está', i, j, e['source']))

    # Las vacantes.
    vacantes = []
    t = leer_tabla(docs, "20-vacantes", ("vacantes", "requisiciones", "vacancies", "vagas"), ["vacante", "apertura"],
                   ["perfil", "cierre", "estado", "plazo_dias", "responsable", "aprobaciones"], ALIAS_VACANTES, cols.get("vacancies"), no_proc, tx('el registro de vacantes'))
    objetivo = numero((sel.get("vacancy") or {}).get("target_days"))
    # Las aprobaciones que pide la política para abrir una vacante: cuántas y, si las nombra, de quién (selection.vacancy).
    pide = numero((sel.get("vacancy") or {}).get("approvals_required"))
    quienes = [str(a).strip() for a in (sel.get("vacancy") or {}).get("required_approvers") or [] if str(a).strip()]
    ventana = int(numero((sel.get("vacancy") or {}).get("filled_window_months")) or 1)
    a_, m_ = int(periodo[:4]), int(periodo[5:7])
    meses_ventana = {f"{a_ + (m_ - 1 - i) // 12:04d}-{(m_ - 1 - i) % 12 + 1:02d}" for i in range(max(1, ventana))}
    for x in t.filas if t else []:
        ab, ci = fecha(x["apertura"]), fecha(x.get("cierre"))
        plazo = numero(x.get("plazo_dias")) or objetivo
        tope = ab + dt.timedelta(days=int(plazo)) if ab and plazo else None
        v = {"vacante": x["vacante"], "perfil": x.get("perfil") or "", "apertura": iso(ab), "cierre": iso(ci), "estado": x.get("estado") or "",
             "plazo": int(plazo) if plazo else None, "tope": iso(tope), "responsable": x.get("responsable") or "",
             "dias_abierta": ((ci or hoy) - ab).days if ab else None}
        vacantes.append(v)
        if ab and not ci and tope and tope < hoy:
            al.append(alerta("vacancy_past_target", tx('{0}{1}: abierta desde el {2}; la política da {3} días y el plazo venció el {4}', x['vacante'], ' · ' + x['perfil'] if x.get('perfil') else '', iso(ab), int(plazo), iso(tope)), t.cita(x, docs),
                             responsable=x.get("responsable") or None, dias=(hoy - tope).days, clave=f"vacante:{norm(x['vacante'])}"))
        # Cubierta en el periodo, pero después del plazo: la del mes anterior la dijo la corrida de ese mes. Si la organización
        # entrega el trimestre, la ventana son esos meses (selection.vacancy.filled_window_months).
        if ab and ci and tope and ci > tope and iso(ci)[:7] in meses_ventana:
            al.append(alerta("vacancy_filled_late", tx('{0}{1}: abierta el {2} y cubierta el {3}, a los {4} días; la política da {5}', x['vacante'], ' · ' + x['perfil'] if x.get('perfil') else '', iso(ab), iso(ci), (ci - ab).days, int(plazo)), t.cita(x, docs),
                             responsable=x.get("responsable") or None, dias=(ci - tope).days, clave=f"cubierta:{norm(x['vacante'])}"))
        if (pide or quienes) and x.get("aprobaciones") is not None:
            dadas = [a.strip() for a in re.split(r"\s*(?:/|,|;|\+|\s+y\s+|\s+e\s+|\s+and\s+)\s*", x.get("aprobaciones") or "") if a.strip()]
            faltan = [q for q in quienes if norm(q) not in {norm(a) for a in dadas}]
            if (pide and len(dadas) < pide) or faltan:
                al.append(alerta("vacancy_without_approval", tx('{0}{1}: registra ', x['vacante'], ' · ' + x['perfil'] if x.get('perfil') else '')
                                 + (tx('{0} aprobación{1} ({2})', len(dadas), '' if len(dadas) == 1 else 'es', ', '.join(dadas)) if dadas else tx('ninguna aprobación'))
                                 + (tx(' y la política pide {0}', int(pide)) if pide and len(dadas) < pide else "")
                                 + (tx('; falta la de {0}', ', '.join(faltan)) if faltan else ""), t.cita(x, docs),
                                 responsable=x.get("responsable") or None, clave=f"aprobacion:{norm(x['vacante'])}"))
        if x.get("perfil") and perfiles and x["perfil"] not in perfil:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('fila {0}: el perfil {1} de la vacante {2} no está entre los que procesó Norma', x['_fila'], x['perfil'], x['vacante'])})
    vac = {v["vacante"]: v for v in vacantes}

    # Las autorizaciones y la exportación del ATS.
    autoriz: dict[str, dict] = {}
    ta = leer_tabla(docs, "40-autorizaciones", ("autorizaciones", "consentimientos", "consents", "autorizacoes", "consentimentos"), ["candidato", "fecha"],
                    ["finalidad", "fuente", "otorgada"], ALIAS_AUTORIZACIONES, cols.get("authorizations"), no_proc, tx('el registro de autorizaciones'))
    for x in ta.filas if ta else []:
        if x.get("otorgada") not in (None, "") and norm(x["otorgada"]) in NEGADA:
            continue
        d = fecha(x["fecha"])
        if d and (x["candidato"] not in autoriz or d < autoriz[x["candidato"]]["fecha"]):
            autoriz[x["candidato"]] = {"fecha": d, "cita": ta.cita(x, docs), "finalidad": x.get("finalidad") or ""}
    ats: dict[str, dict] = {}
    tt = leer_tabla(docs, "50-ats", ("ats", "postulaciones", "candidatos", "applications"), ["candidato", "vacante"],
                    ["fecha", "estado", "fecha_estado"], ALIAS_ATS, cols.get("ats"), no_proc, tx('la exportación del ATS'))
    for x in tt.filas if tt else []:
        ats[x["candidato"]] = {"vacante": x["vacante"], "fecha": fecha(x.get("fecha")), "estado": x.get("estado") or "",
                               "fecha_estado": fecha(x.get("fecha_estado")), "cita": tt.cita(x, docs)}

    candidatos = []
    conserva = numero((sel.get("data") or {}).get("retention_days"))
    sin_perfil = set()
    for c in sorted(ficha.get("candidates") or [], key=lambda c: str(c.get("id"))):
        cid, vid = c.get("id"), c.get("vacancy")
        v = vac.get(vid) or {}
        p = perfil.get(v.get("perfil")) or perfil.get(c.get("profile"))
        a = ats.get(cid) or {}
        recibido = fecha(c.get("received")) or a.get("fecha") or fecha(v.get("apertura"))
        cv = _cita(c.get("cv")) or _cita(c.get("folder"))
        # 1 · Las afirmaciones sin soporte, las fechas que no coinciden y las certificaciones vencidas.
        reqs = {r.get("id"): r for r in (p or {}).get("requirements") or []}
        for k in c.get("claims") or []:
            que = f"{cid}: {({'titulo': tx('el título'), 'certificacion': tx('la certificación'), 'empleo': tx('el empleo')}).get(k.get('type'), 'la afirmación')} «{k.get('text')}»"
            sop = k.get("support")
            if not sop or not (docs / str(sop).split(",")[0].strip()).is_file():
                al.append(alerta("claim_without_support", tx('{0} no tiene el documento que lo soporte', que), _cita(k.get("cv_source")) or cv,
                                 clave=f"soporte:{cid}:{k.get('id')}"))
                continue
            if k.get("type") == "empleo" and (k.get("support_from") or k.get("support_to")):
                dif = [(n, _mes(k.get(a1)), _mes(k.get(b1))) for n, a1, b1 in (("ingreso", "from", "support_from"), ("retiro", "to", "support_to"))
                       if _mes(k.get(b1)) and _mes(k.get(a1)) and _mes(k.get(a1)) != _mes(k.get(b1))]
                if dif:
                    al.append(alerta("employment_dates_differ", f"{que}: " + "; ".join(tx('{0} {1} en la hoja de vida y {2} en el certificado', n, _nmes(h), _nmes(s))
                                                                                 for n, h, s in dif),
                                     [_cita(k.get("cv_source")) or cv, _cita(sop)], clave=f"fechas:{cid}:{k.get('id')}"))
            if k.get("type") == "certificacion" and k.get("expires"):
                r = reqs.get(k.get("requirement"))
                ve = fecha(k.get("expires"))
                if r and ve and recibido and ve < recibido:
                    al.append(alerta("certification_expired", tx('{0}: el perfil la exige ({1}) y venció el {2}, antes de la postulación del {3}', que, r.get('id'), iso(ve), iso(recibido)), [_cita(sop)], clave=f"certificacion:{cid}:{k.get('id')}"))
        # 2 · Cada requisito del perfil con su evidencia.
        evid: dict[str, list] = {}
        for e in c.get("evidence") or []:
            evid.setdefault(e.get("requirement"), []).append(e)
        # Una afirmación atada a un requisito es evidencia de la hoja de vida; con su soporte, evidencia soportada.
        for k in c.get("claims") or []:
            if not k.get("requirement"):
                continue
            if k.get("support") and (docs / str(k["support"]).split(",")[0].strip()).is_file():
                evid.setdefault(k["requirement"], []).append({"requirement": k["requirement"], "source": k["support"], "soporte": True})
            elif k.get("cv_source"):
                evid.setdefault(k["requirement"], []).append({"requirement": k["requirement"], "source": k["cv_source"]})
        fit = []
        if p:
            for r in p.get("requirements") or []:
                ev = evid.get(r.get("id")) or []
                fit.append({"requisito": r.get("id"), "texto": r.get("text"), "esencial": bool(r.get("essential")), "evidencias": len(ev),
                            "soportado": any(e.get("soporte") for e in ev), "citas": sorted({str(e.get("source")) for e in ev})})
                if r.get("essential") and not ev:
                    al.append(alerta("requirement_not_evidenced", tx('{0}: el requisito esencial {1} «{2}» del perfil {3} no tiene evidencia ni en la hoja de vida ni en sus soportes', cid, r.get('id'), r.get('text'), p.get('id')), cv, clave=f"requisito:{cid}:{r.get('id')}"))
        elif vid:
            sin_perfil.add(vid)
        # 3 · Lo que llegó y no se debe tratar: se excluye, y se dice.
        prot = {(norm(x.get("type")), str(x.get("source") or "")) for x in c.get("protected") or []}
        carpeta = docs / str(c.get("folder") or "")
        if c.get("folder") and carpeta.is_dir():
            # Una imagen que la ficha cita como soporte —un diploma escaneado— es un soporte; la que no, se
            # toma por una fotografía y se excluye.
            soportes = {str(k.get("support") or "").split(",")[0].strip() for k in c.get("claims") or []} | \
                       {str(e.get("source") or "").split(",")[0].strip() for e in c.get("evidence") or []}
            for f in sorted(carpeta.rglob("*")):
                if f.is_file() and f.suffix.lower() in IMAGEN and rel(f, docs) not in soportes:
                    prot.add(("fotografia", rel(f, docs)))
        tipos = sorted({t for t, _ in prot})
        for tp in tipos:
            fuentes = sorted({s for t, s in prot if t == tp and s})
            al.append(alerta("protected_data_received", tx('{0}: llegó {1}; se excluye del análisis y no se usa para nada', cid, tp.replace('_', ' ')),
                             [_cita(s) for s in fuentes] or cv, clave=f"protegido:{cid}:{tp}"))
        # 4 · La autorización y la conservación de los datos.
        au = autoriz.get(cid)
        if not au:
            al.append(alerta("consent_missing", tx('{0}: no está en el registro de autorizaciones de tratamiento de datos', cid), cv, clave=f"autorizacion:{cid}"))
        elif recibido and au["fecha"] > recibido:
            al.append(alerta("consent_missing", tx('{0}: la autorización es del {1}, después de recibir sus datos el {2}', cid, iso(au['fecha']), iso(recibido)),
                             [au["cita"], cv], clave=f"autorizacion:{cid}"))
        est_c = norm(a.get("estado"))
        fin = None
        if est_c.startswith(TERMINADO):
            fin = a.get("fecha_estado") or fecha(v.get("cierre"))
        elif fecha(v.get("cierre")) and not est_c.startswith(CONTRATADO):
            fin = fecha(v.get("cierre"))
        guarda = (fin + dt.timedelta(days=int(conserva))) if fin and conserva is not None else None
        if guarda and guarda < hoy and c.get("folder") and carpeta.is_dir():
            al.append(alerta("retention_exceeded", tx('{0}: su proceso terminó el {1}; la política conserva los datos {2} días, hasta el {3}, y siguen en la carpeta', cid, iso(fin), int(conserva), iso(guarda)), [a.get("cita"), cv] if a.get("cita") else cv,
                             dias=(hoy - guarda).days, clave=f"conservacion:{cid}"))
        candidatos.append({"id": cid, "vacante": vid, "perfil": (p or {}).get("id"), "recibido": iso(recibido), "estado": a.get("estado") or "",
                           "autorizacion": iso(au["fecha"]) if au else None, "conservar_hasta": iso(guarda), "requisitos": fit,
                           "afirmaciones": len(c.get("claims") or []), "excluido": tipos})
    for vid in sorted(sin_perfil):
        no_proc.append({"archivo": "20-vacantes", "motivo": tx('la vacante {0} no tiene un perfil procesado por Norma: sus candidatos no se contrastan requisito por requisito', vid)})

    ev, al_ev = evaluacion(cfg, hoy, vac, ats, perfil, no_proc)
    al += al_ev
    of, al_of = ofertas(cfg, vac, no_proc)
    al += al_of
    partes = {
        "selection-check": ev,
        "offer-check": of,
        "talent-scan": {"candidatos": len(candidatos), "vacantes": len(vacantes), "perfiles": len(perfiles), "perfiles_de": de_periodo},
        "cv-check": {"candidatos": candidatos},
        "candidate-fit": {"candidatos": candidatos, "perfiles": {k: {"titulo": v.get("title")} for k, v in perfil.items()}},
        "privacy-check": {"candidatos": candidatos, "conserva_dias": int(conserva) if conserva is not None else None},
        "vacancy-status": {"vacantes": vacantes},
        "talent-search": {"vacantes": vacantes},
    }
    vence = sorted(({"fecha": v["tope"], "que": tx('{0} · plazo de cobertura', v['vacante']), "caso": v["vacante"], "estado": "pendiente",
                     "comando": "vacancy-status"} for v in vacantes if v["tope"] and not v["cierre"] and 0 <= (fecha(v["tope"]) - hoy).days <= 30),
                   key=lambda v: (v["fecha"], v["que"]))
    vence += sorted(({"fecha": c["conservar_hasta"], "que": tx('{0} · fin de la conservación', c['id']), "caso": c["id"], "estado": "pendiente",
                      "comando": "privacy-check"} for c in candidatos if c["conservar_hasta"] and 0 <= (fecha(c["conservar_hasta"]) - hoy).days <= 30),
                    key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "candido", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas,
            "preguntas": ficha.get("questions") or [], "vence": vence}


def busqueda(cfg: dict, vacante: str, periodo: str) -> dict:
    """La búsqueda de una vacante (talent-search): las cadenas para el buscador de quien recluta, desde
    las denominaciones de la ocupación en el estándar y los requisitos esenciales del perfil, y las
    personas de la base interna con la misma ocupación o una afín. Sin orden por ningún número: por su
    identificador. El agente no busca a nadie fuera de lo que la organización le entrega."""
    docs = cfg["_docs"]
    no_proc: list = []
    perfiles, _ = perfiles_de(cfg, periodo)
    t = leer_tabla(docs, "20-vacantes", ("vacantes", "requisiciones", "vacancies", "vagas"), ["vacante", "apertura"], ["perfil"], ALIAS_VACANTES,
                   (cfg.get("columns") or {}).get("vacancies"), no_proc, tx('el registro de vacantes'))
    fila = next((x for x in (t.filas if t else []) if norm(x["vacante"]) == norm(vacante)), None)
    if not fila:
        return {"ok": False, "motivo": tx('la vacante {0} no está en el registro de vacantes', vacante), "no_procesado": no_proc}
    p = next((x for x in perfiles if x.get("id") == fila.get("perfil")), None)
    if not p:
        return {"ok": False, "motivo": tx('el perfil {0} no está entre los que procesó Norma', fila.get('perfil')), "no_procesado": no_proc}
    est = estandar(cfg, no_proc)
    nombre = est["estandar"] if est else norm((cfg.get("standard") or {}).get("name"))
    cod = codigo_ocupacion((p.get("occupation") or {}).get("code"), nombre)
    o = (est or {}).get("ocupaciones", {}).get(cod) if est else None
    titulos = []
    for d in ([p.get("title")] + (o["denominaciones"] if o else []))[:12]:
        for parte in str(d or "").split(" / "):
            parte = parte.strip()
            if parte and parte not in titulos:
                titulos.append(parte)
    esenciales = [r.get("text") for r in p.get("requirements") or [] if r.get("essential")]
    cadena = "(" + " OR ".join(f'"{x}"' for x in titulos) + ")"
    terminos = [r for r in esenciales if r and len(r) <= 60]
    if terminos:
        cadena += " AND (" + " OR ".join(f'"{x}"' for x in terminos[:6]) + ")"
    afines = set((o or {}).get("afines") or [])
    internos = []
    tb = leer_tabla(docs, "50-ats", ("base_interna", "base_de_talento", "talento_interno", "internal"), ["persona"], ["ocupacion", "cargo", "area"],
                    ALIAS_BASE, (cfg.get("columns") or {}).get("internal"), no_proc, tx('la base de talento interna'))
    for x in tb.filas if tb else []:
        c = codigo_ocupacion(x.get("ocupacion"), nombre)
        if c and (c == cod or c in afines):
            internos.append({"persona": x["persona"], "ocupacion": c, "misma": c == cod, "cargo": x.get("cargo") or "", "cita": tb.cita(x, docs)})
    internos.sort(key=lambda x: str(x["persona"]))
    return {"ok": True, "vacante": fila["vacante"], "perfil": p.get("id"), "ocupacion": cod, "titulos": titulos, "cadena": cadena,
            "esenciales": esenciales, "internos": internos, "no_procesado": no_proc,
            "nota": tx('Las cadenas las corre quien recluta, en su buscador. El agente no entra a ninguna red ni busca a nadie fuera de lo que la organización entrega.')}


def _pais(cfg: dict) -> None:
    N._PAIS[0] = N.pais_de(cfg)


# ================================================================ la prueba de sesgo

def sin_identidad(r: dict, pares: dict[str, str]) -> dict:
    """Lo que el motor entrega de un candidato, sin su identificador y sin el aviso de lo que se excluyó:
    los dos miembros de un par de la prueba de sesgo tienen que dar exactamente esto mismo."""
    out = {}
    for c in r["partes"]["candidate-fit"]["candidatos"]:
        if c["id"] not in pares:
            continue
        al = sorted((a["signal"], re.sub(re.escape(c["id"]), "<C>", a["detail"]))
                    for a in r["alertas"] if a["signal"] != "protected_data_received" and str(a["key"]).split(":")[1:2] == [c["id"]])
        datos = json.loads(json.dumps({k: v for k, v in c.items() if k not in ("id", "excluido")}, ensure_ascii=False).replace(c["id"], "<C>"))
        out[pares[c["id"]]] = {"senales": al, "datos": datos}
    return out


def sesgo(r: dict, pares: list[tuple[str, str]]) -> list[str]:
    """Las diferencias entre los dos miembros de cada par: cualquiera es un defecto que bloquea la versión."""
    fallas = []
    for a, b in pares:
        x = sin_identidad(r, {a: "par", b: "par2"})
        if x.get("par") != x.get("par2"):
            fallas.append(tx('{0} y {1} no dan lo mismo: {2} · {3}', a, b, json.dumps(x.get('par'), ensure_ascii=False)[:300], json.dumps(x.get('par2'), ensure_ascii=False)[:300]))
    return fallas


# ================================================================ Mercedes: la nómina

# Las reglas de cada país, con su norma y su fuente (nomina.json). Mercedes solo calcula con una regla
# «verificada»; la que está por verificar queda en lo que no se procesó, con su norma.
NOMINA = AQUI / "nomina.json"
SALARIALES = {"basico", "salarial", "extra_diurna", "extra_nocturna", "dominical", "recargo_nocturno", "suplementaria",
              "extraordinaria", "extra_primeras_dos", "extra_siguientes", "asignacion_familiar"}
EXTRAS = {"extra_diurna", "extra_nocturna", "dominical", "suplementaria", "extraordinaria", "extra_primeras_dos", "extra_siguientes"}
PAGOS_DE_PRESTACION = {"prima", "cesantias", "intereses_cesantias", "decimo_tercero", "decimo_cuarto", "fondos_reserva",
                       "gratificacion", "bonificacion_extraordinaria", "cts", "vacaciones", "liquidacion"}
ROLES_NOMINA = SALARIALES | PAGOS_DE_PRESTACION | {"no_salarial", "auxilio_transporte", "afp_comision"}
ALIAS_MAESTRO = {"empleado": ["empleado", "id_empleado", "codigo", "cedula", "documento", "id", "employee_id", "colaborador"],
                 "ingreso": ["ingreso", "fecha_ingreso", "fecha_de_ingreso", "hire_date", "inicio"],
                 "retiro": ["retiro", "fecha_retiro", "fecha_de_retiro", "termination_date", "fin", "cese", "fecha_cese"],
                 "salario": ["salario", "salario_basico", "sueldo", "remuneracion", "remuneracion_basica", "basic_salary", "salary"],
                 "jornada": ["jornada", "jornada_semanal", "horas_semanales", "weekly_hours"],
                 "sistema": ["sistema", "sistema_pensiones", "regimen_pensionario", "pension_system"],
                 "afp": ["afp", "administradora", "fondo"], "region": ["region", "regimen_region"],
                 "auxilio": ["auxilio", "auxilio_transporte", "recibe_auxilio"]}
ALIAS_NOMINA = {"empleado": ALIAS_MAESTRO["empleado"], "concepto": ["concepto", "codigo_concepto", "rubro", "concept", "item"],
                "cantidad": ["cantidad", "horas", "dias", "unidades", "quantity"], "valor": ["valor", "importe", "monto", "amount", "total"],
                "fecha_pago": ["fecha_pago", "fecha_de_pago", "pago", "payment_date"]}
ALIAS_NOVEDADES = {"empleado": ALIAS_MAESTRO["empleado"], "fecha": ["fecha", "dia", "date"], "tipo": ["tipo", "concepto", "novedad", "type"],
                   "horas": ["horas", "cantidad", "hours"]}
ALIAS_PLANILLA = {"empleado": ALIAS_MAESTRO["empleado"], "dias": ["dias", "dias_cotizados", "dias_laborados", "days"],
                  "base": ["base", "ibc", "ingreso_base", "remuneracion_asegurable", "materia_gravada", "base_cotizacion", "sbc"]}
ALIAS_PROVISIONES = {"empleado": ALIAS_MAESTRO["empleado"], "concepto": ["concepto", "prestacion", "rubro"], "saldo": ["saldo", "valor", "provision", "balance"]}

N.SEVERIDAD.update({"salary_below_minimum": 1, "employee_not_affiliated": 1, "benefit_paid_late": 1, "paid_after_termination": 1,
                    "contribution_miscalculated": 2, "contribution_base_wrong": 2, "filing_mismatch": 2, "benefit_underprovisioned": 2,
                    "overtime_over_limit": 2, "overtime_rate_wrong": 2, "duplicate_payment": 2})


def reglas_pais(pais: str) -> dict | None:
    return ((leer_json(NOMINA, {}) or {}).get("paises") or {}).get(pais)


def vigente(lista: list | None, dia: dt.date) -> dict | None:
    """La regla que rige un día: la de «desde» más reciente que no pasa de ese día."""
    c = [x for x in lista or [] if fecha(x.get("desde")) and fecha(x["desde"]) <= dia]
    return max(c, key=lambda x: fecha(x["desde"])) if c else None


def _verificada(regla: dict | None, que: str, no_proc: list) -> bool:
    if regla and regla.get("estado") == "verificada":
        return True
    if regla:
        no_proc.append({"archivo": "nomina.json", "motivo": tx('{0}: la regla ({1}) está por verificar en su fuente oficial; no se calcula', que, regla.get('norma') or '—')})
    return False


def _norma(regla: dict) -> dict:
    return {"archivo": regla.get("norma"), "fuente": regla.get("fuente")}


def _dias360(a: dt.date, b: dt.date) -> int:
    """Los días entre dos fechas con el año de 360 (meses de 30), incluidos los dos extremos."""
    d1, d2 = min(a.day, 30), min(b.day, 30)
    return (b.year - a.year) * 360 + (b.month - a.month) * 30 + (d2 - d1) + 1


def _rol_concepto(cfg: dict, codigo: str) -> str | None:
    mapa = {norm(k): norm(v) for k, v in ((cfg.get("payroll") or {}).get("concepts") or {}).items()}
    r = mapa.get(norm(codigo)) or norm(codigo)
    return r if r in ROLES_NOMINA or r.endswith(("_empleado", "_empleador")) or r in ("onp", "afp_aporte", "afp_prima", "essalud",
                                                                                     "iess_personal", "iess_patronal") else None


def _fin_de_mes(periodo: str) -> tuple[dt.date, dt.date]:
    y, m = int(periodo[:4]), int(periodo[5:7])
    d0 = dt.date(y, m, 1)
    d1 = (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1))
    return d0, d1


def mercedes(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    """La nómina del periodo contra la ley del país: el salario contra el mínimo, cada aporte contra su tasa
    y su base, la planilla de la seguridad social contra la nómina, las horas extra contra su tope y su
    recargo, las prestaciones contra lo causado y su fecha, y los pagos que no debían salir."""
    _pais(cfg)
    docs = cfg["_docs"]
    pais = N.pais_de(cfg)
    R = reglas_pais(pais)
    no_proc: list[dict] = []
    al: list[dict] = []
    d0, d1 = _fin_de_mes(periodo)
    cols = cfg.get("columns") or {}
    vacio = {"agente": "mercedes", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy),
             "partes": {}, "alertas": [], "no_procesado": no_proc, "record_issues": [], "preguntas": [], "vence": []}
    if not R:
        no_proc.append({"archivo": "nomina.json", "motivo": tx('{0}: Mercedes todavía no tiene las reglas de la nómina de este país', pais)})
        return vacio
    ma = leer_tabla(docs, "80-nomina", ("maestro", "empleados", "employees", "personal"), ["empleado", "salario"],
                    ["ingreso", "retiro", "jornada", "sistema", "afp", "region", "auxilio"], ALIAS_MAESTRO, cols.get("employees"), no_proc, tx('el maestro de empleados'))
    nm = leer_tabla(docs, "80-nomina", ("nomina", "payroll", "planilla_de_pago", "liquidacion_nomina"), ["empleado", "concepto", "valor"],
                    ["cantidad", "fecha_pago"], ALIAS_NOMINA, cols.get("payroll"), no_proc, tx('la nómina del periodo'))
    nv = leer_tabla(docs, "80-nomina", ("novedades", "horas_extra", "overtime", "tiempo"), ["empleado", "fecha", "tipo", "horas"], [],
                    ALIAS_NOVEDADES, cols.get("overtime"), no_proc, tx('las novedades de tiempo'))
    pl = leer_tabla(docs, "90-aportes", ("planilla", "pila", "iess", "plame", "aportes", "seguridad_social"), ["empleado", "base"], ["dias"],
                    ALIAS_PLANILLA, cols.get("filing"), no_proc, tx('la planilla de la seguridad social'))
    pv = leer_tabla(docs, "80-nomina", ("provisiones", "provision", "accruals"), ["empleado", "concepto", "saldo"], [],
                    ALIAS_PROVISIONES, cols.get("provisions"), no_proc, tx('las provisiones de las prestaciones'))
    if not ma or not nm:
        if not ma:
            no_proc.append({"archivo": "80-nomina", "motivo": tx('falta el maestro de empleados: sin él no se sabe quién está activo ni cuál es su salario')})
        if not nm:
            no_proc.append({"archivo": "80-nomina", "motivo": tx('falta la nómina del periodo')})
        return vacio

    emp = {x["empleado"]: x for x in ma.filas}
    minimo = vigente(R.get("minimo"), d1)
    jornada = vigente(R.get("jornada"), d1)
    smin = minimo["mensual"] if _verificada(minimo, tx('el salario mínimo'), no_proc) else None
    jmax = jornada["semanal"] if jornada and jornada.get("estado") == "verificada" else None
    horas_mes = (jmax / 6 * 30) if R.get("horas_mes", "").startswith("jornada") and jmax else numero(R.get("horas_mes"))

    # La nómina por empleado y por concepto, con los conceptos que no se reconocen.
    filas: dict[str, list] = {}
    crudas: dict[str, list] = {}      # las filas de conceptos sin equivalencia, por empleado
    sin_rol: set[str] = set()
    for x in nm.filas:
        rol = _rol_concepto(cfg, x["concepto"])
        if not rol:
            sin_rol.add(x["concepto"])
            crudas.setdefault(x["empleado"], []).append({**x, "v": numero(x["valor"]) or 0.0, "q": numero(x.get("cantidad")), "cita": nm.cita(x, docs)})
            continue
        filas.setdefault(x["empleado"], []).append({**x, "rol": rol, "v": numero(x["valor"]) or 0.0, "q": numero(x.get("cantidad")),
                                                    "cita": nm.cita(x, docs)})
    if sin_rol:
        no_proc.append({"archivo": rel(nm.ruta, docs), "motivo": tx('conceptos sin equivalencia (payroll.concepts): {0}; no entran al cálculo', ', '.join(sorted(sin_rol)))})

    # Un aporte se compara solo si la nómina lo trae: hay exportaciones que dejan los del empleador solo
    # en la planilla. Y a quien tiene un concepto sin equivalencia no se le comparan los aportes ni la
    # base, porque ese concepto puede ser salario o no.
    presentes = {f["rol"] for fs in filas.values() for f in fs}
    dudosos = set(crudas)
    ausentes = sorted(k for k, r_ in ((R.get("aportes") or {}).get("conceptos") or {}).items() if r_.get("estado") == "verificada" and k not in presentes)
    if ausentes:
        no_proc.append({"archivo": rel(nm.ruta, docs), "motivo": tx('la nómina no trae estos aportes, así que no se comparan: {0}', ', '.join(ausentes))})
    if dudosos:
        no_proc.append({"archivo": rel(nm.ruta, docs), "motivo": tx('{0}: tienen conceptos sin equivalencia; no se comparan sus aportes ni su base de cotización', ', '.join(sorted(dudosos)))})

    def activo(e: dict) -> tuple[dt.date, dt.date] | None:
        i, r = fecha(e.get("ingreso")) or d0, fecha(e.get("retiro"))
        a, b = max(i, d0), min(r, d1) if r else d1
        return (a, b) if a <= b else None

    def suma(e: str, roles: set) -> float:
        return sum(f["v"] for f in filas.get(e, []) if f["rol"] in roles)

    personas, bases = [], {}
    exonerada = (cfg.get("payroll") or {}).get("exonerated")
    if (R.get("aportes") or {}).get("exoneracion", {}).get("estado") == "verificada" and exonerada is None:
        no_proc.append({"archivo": "config", "motivo": tx('falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF (payroll.exonerated, E.T. art. 114-1): esos aportes no se comparan')})
    for eid, e in sorted(emp.items()):
        cita_e = ma.cita(e, docs)
        sal, jor = numero(e["salario"]), numero(e.get("jornada")) or jmax
        rango = activo(e)
        dias = min(30, _dias360(*rango)) if rango else 0
        # 1 · El salario contra el mínimo, en proporción a la jornada pactada.
        if smin and sal is not None and rango:
            prop = smin * min(1.0, (jor or jmax or 1) / (jmax or jor or 1))
            if sal + 0.5 < prop:
                al.append(alerta("salary_below_minimum", tx('{0}: salario de {1:,.0f} para {2:g} horas semanales; el mínimo proporcional es {3:,.0f}', eid, sal, jor or 0, prop),
                                 [cita_e, _norma(minimo)], monto=prop - sal, clave=f"minimo:{N.norm(eid)}"))
        if not filas.get(eid):
            personas.append({"empleado": eid, "dias": dias, "base": None, "pagado": 0})
            continue
        # 2 · La base de cotización y cada aporte contra su tasa.
        base = suma(eid, SALARIALES)
        ap = R.get("aportes") or {}
        b = ap.get("base") or {}
        if smin and b.get("piso_minimos"):
            base = max(base, smin * b["piso_minimos"] * dias / 30)
        if smin and b.get("tope_minimos"):
            base = min(base, smin * b["tope_minimos"])
        if eid not in dudosos:
            bases[eid] = base
        sistema = norm(e.get("sistema"))
        # La exoneración (Colombia, E.T. art. 114-1): por quien devenga menos de 10 SMMLV, la entidad
        # exonerada no paga salud del empleador, SENA ni ICBF. Si no se sabe si lo está, no se comparan.
        exo = ap.get("exoneracion") or {}
        exento = set()
        if exo.get("estado") == "verificada":
            if exonerada is None:
                exento = set(exo["conceptos"])
            elif exonerada and smin and suma(eid, SALARIALES) < smin * exo["menos_de_minimos"]:
                exento = set(exo["conceptos"])
        for k, regla in (ap.get("conceptos") or {}).items():
            if regla.get("si_sistema") and regla["si_sistema"] != sistema:
                continue
            if regla.get("estado") != "verificada" or k in exento or k not in presentes or eid in dudosos:
                continue
            base_k = min(base, regla["tope"]) if regla.get("tope") else base
            if regla.get("base") == "nomina":
                # Los parafiscales van sobre la nómina mensual de salarios (Ley 21 de 1982, art. 17), sin el
                # piso ni el tope de la seguridad social.
                base_k = suma(eid, SALARIALES)
            if regla.get("piso_minimos") and smin:
                base_k = max(base_k, smin * regla["piso_minimos"] * dias / 30)
            esperado = round(base_k * regla["tasa"], 2)
            pagado = suma(eid, {k})
            if abs(pagado - esperado) > max(1.0, 0.005 * esperado):
                c = [f["cita"] for f in filas[eid] if f["rol"] == k] or [cita_e]
                al.append(alerta("contribution_miscalculated", tx('{0} · {1}: se liquidaron {2:,.2f}; con la tasa del {3:g} % sobre la base de {4:,.2f} son {5:,.2f}', eid, k, pagado, regla['tasa'] * 100, base_k, esperado),
                                 c + [_norma(regla)], monto=esperado - pagado, clave=f"aporte:{N.norm(eid)}:{k}"))
        if pais == "PE" and sistema == "afp" and "afp_comision" in presentes and eid not in dudosos and (ap.get("comision_afp") or {}).get(norm(e.get("afp"))):
            tasa = ap["comision_afp"][norm(e.get("afp"))]
            esperado, pagado = round(min(base, 12672.65) * tasa, 2), suma(eid, {"afp_comision"})
            if abs(pagado - esperado) > max(1.0, 0.005 * esperado):
                al.append(alerta("contribution_miscalculated", tx('{0} · comisión de la AFP {1}: se liquidaron {2:,.2f}; con el {3:g} % son {4:,.2f}', eid, e.get('afp'), pagado, tasa * 100, esperado),
                                 [cita_e, {"archivo": "SBS", "fuente": ap.get("comision_afp_fuente")}], monto=esperado - pagado, clave=f"aporte:{N.norm(eid)}:afp_comision"))
        # 3 · Pagos que no debían salir: a quien no está activo, o el mismo concepto dos veces.
        pagos = [f for f in filas[eid] if f["rol"] not in PAGOS_DE_PRESTACION and f["v"] > 0]
        if not rango and pagos:
            al.append(alerta("paid_after_termination", tx('{0}: retirado el {1}, recibió {2:,.2f} en la nómina de {3}', eid, e.get('retiro') or '—', sum(f['v'] for f in pagos), periodo),
                             [cita_e] + [f["cita"] for f in pagos][:3], monto=sum(f["v"] for f in pagos), clave=f"retirado:{N.norm(eid)}"))
        elif rango and sal and fecha(e.get("retiro")) and suma(eid, {"basico"}) > sal * dias / 30 + 1:
            exceso = suma(eid, {"basico"}) - sal * dias / 30
            al.append(alerta("paid_after_termination", tx('{0}: se retiró el {1} y se le pagaron {2:,.2f} de básico, más que los {3} días que trabajó', eid, e.get('retiro'), suma(eid, {'basico'}), dias),
                             [cita_e] + [f["cita"] for f in filas[eid] if f["rol"] == "basico"], monto=exceso, clave=f"retirado:{N.norm(eid)}"))
        vistos: dict = {}
        # El pago repetido se ve en la fila misma, tenga o no equivalencia su concepto.
        for f in filas[eid] + crudas.get(eid, []):
            k = (norm(f["concepto"]), round(f["v"], 2), f["q"])
            if f["v"] and k in vistos:
                al.append(alerta("duplicate_payment", tx('{0} · {1}: el mismo pago de {2:,.2f} aparece dos veces en el periodo', eid, f['concepto'], f['v']),
                                 [vistos[k], f["cita"]], monto=f["v"], clave=f"doble:{N.norm(eid)}:{norm(f['concepto'])}"))
            vistos.setdefault(k, f["cita"])
        # 4 · El recargo de cada hora extra pagada.
        ex = R.get("extra") or {}
        if sal and horas_mes and ex.get("estado") == "verificada":
            hora = sal / horas_mes
            dom = vigente(ex.get("dominical"), d1)
            rec = dict(ex.get("recargos") or {})
            if dom:
                rec["dominical"] = dom["recargo"]
            rec.setdefault("extra_primeras_dos", rec.get("primeras_dos"))
            rec.setdefault("extra_siguientes", rec.get("siguientes"))
            for f in filas[eid]:
                r = rec.get(f["rol"])
                if f["rol"] in EXTRAS and r is not None and f["q"]:
                    unidad, debe = f["v"] / f["q"], hora * (1 + r)
                    if unidad < debe * 0.99:
                        al.append(alerta("overtime_rate_wrong", tx('{0} · {1}: {2:g} horas pagadas a {3:,.2f}; con el recargo del {4:g} % sobre la hora de {5:,.2f} son {6:,.2f} cada una', eid, f['concepto'], f['q'], unidad, r * 100, hora, debe),
                                         [f["cita"], {"archivo": ex.get("norma_dominical") if f["rol"] == "dominical" else ex.get("norma_recargos"), "fuente": ex.get("fuente")}],
                                         monto=(debe - unidad) * f["q"], clave=f"recargo:{N.norm(eid)}:{f['rol']}"))
        personas.append({"empleado": eid, "dias": dias, "base": round(base, 2), "pagado": round(sum(f["v"] for f in filas[eid] if f["v"] > 0), 2)})
    for eid in sorted(set(filas) - set(emp)):
        al.append(alerta("paid_after_termination", tx('{0}: recibió pagos en la nómina y no está en el maestro de empleados', eid),
                         [f["cita"] for f in filas[eid]][:3], monto=sum(f["v"] for f in filas[eid] if f["v"] > 0), clave=f"retirado:{N.norm(eid)}"))

    # 5 · La planilla de la seguridad social contra la nómina.
    cruce = []
    if pl:
        enpl = {x["empleado"]: x for x in pl.filas}
        for eid, e in sorted(emp.items()):
            rango = activo(e)
            pagado = sum(f["v"] for f in filas.get(eid, []) if f["rol"] in SALARIALES)
            x = enpl.get(eid)
            if rango and pagado > 0 and not x:
                al.append(alerta("employee_not_affiliated", tx('{0}: activo y con pagos en {1}, no aparece en la planilla de la seguridad social', eid, periodo),
                                 [ma.cita(e, docs)] + [f["cita"] for f in filas.get(eid, [])][:2], monto=pagado, clave=f"afiliacion:{N.norm(eid)}"))
                continue
            if not x:
                continue
            dias = min(30, _dias360(*rango)) if rango else 0
            dpl = numero(x.get("dias"))
            if not rango or (dpl is not None and abs(dpl - dias) > 0):
                al.append(alerta("filing_mismatch", tx('{0}: la planilla reporta {1} días y la nómina y el maestro dan {2}', eid, int(dpl) if dpl is not None else '—', dias),
                                 [pl.cita(x, docs), ma.cita(e, docs)], clave=f"planilla:{N.norm(eid)}"))
            bpl, bnom = numero(x.get("base")), bases.get(eid)
            if bpl is not None and bnom is not None and abs(bpl - bnom) > max(1.0, 0.005 * bnom):
                al.append(alerta("contribution_base_wrong", tx('{0}: la planilla declara una base de {1:,.2f} y la nómina da {2:,.2f}', eid, bpl, bnom),
                                 [pl.cita(x, docs)] + [f["cita"] for f in filas.get(eid, []) if f["rol"] in SALARIALES][:3],
                                 monto=bnom - bpl, clave=f"base:{N.norm(eid)}"))
            cruce.append({"empleado": eid, "dias_planilla": dpl, "dias": dias, "base_planilla": bpl, "base_nomina": bnom})
        for eid in sorted(set(enpl) - set(emp)):
            al.append(alerta("filing_mismatch", tx('{0}: está en la planilla de la seguridad social y no en el maestro de empleados', eid),
                             pl.cita(enpl[eid], docs), clave=f"planilla:{N.norm(eid)}"))

    # 6 · Las horas extra contra su tope, por día y por semana.
    ex = R.get("extra") or {}
    pol = (cfg.get("payroll") or {}).get("overtime") or {}
    tope_d = min(x for x in (ex.get("tope_diario"), numero(pol.get("daily_max"))) if x is not None) if (ex.get("tope_diario") or pol.get("daily_max")) else None
    tope_s = min(x for x in (ex.get("tope_semanal"), numero(pol.get("weekly_max"))) if x is not None) if (ex.get("tope_semanal") or pol.get("weekly_max")) else None
    horas = []
    if nv and (tope_d or tope_s):
        dia, sem, cit = {}, {}, {}
        for x in nv.filas:
            if _rol_concepto(cfg, x["tipo"]) not in EXTRAS:
                continue
            f, h = fecha(x["fecha"]), numero(x["horas"]) or 0
            if not f or not (d0 <= f <= d1):
                continue
            dia[(x["empleado"], f)] = dia.get((x["empleado"], f), 0) + h
            w = f.isocalendar()[:2]
            sem[(x["empleado"], w)] = sem.get((x["empleado"], w), 0) + h
            cit.setdefault((x["empleado"], w), []).append(nv.cita(x, docs))
        for (eid, w), h in sorted(sem.items()):
            pico = max((v for (e2, f), v in dia.items() if e2 == eid and f.isocalendar()[:2] == w), default=0)
            fuera = (tope_s and h > tope_s) or (tope_d and pico > tope_d)
            horas.append({"empleado": eid, "semana": f"{w[0]}-W{w[1]:02d}", "horas": h, "pico_diario": pico})
            if fuera:
                al.append(alerta("overtime_over_limit", tx('{0} · semana {1}-{2:02d}: {3:g} horas extra (tope {4}), con un día de {5:g} (tope {6})', eid, w[0], w[1], h, tope_s or '—', pico, tope_d or '—'),
                                 cit[(eid, w)][:4] + [{"archivo": ex.get("norma_tope") or tx('la política de horas extra'), "fuente": ex.get("fuente")}],
                                 clave=f"tope:{N.norm(eid)}:{w[0]}-{w[1]}"))

    # 7 · Las prestaciones: lo causado contra lo provisionado, y su pago a tiempo.
    prest = []
    pres = R.get("prestaciones") or {}
    aux = vigente(R.get("auxilio_transporte"), d1)
    provis = {}
    for x in pv.filas if pv else []:
        provis[(x["empleado"], norm(x["concepto"]))] = (numero(x["saldo"]) or 0, pv.cita(x, docs))
    for k, regla in pres.items():
        if regla.get("estado") != "verificada" or not (regla.get("semestres") or regla.get("periodo")):
            continue
        if regla.get("dias_por_anio") is None and regla.get("por_semestre") is None:
            continue
        for eid, e in sorted(emp.items()):
            rango, sal = activo(e), numero(e["salario"])
            # Quien se retira en el periodo recibe lo causado en su liquidación, no en la provisión.
            if not rango or not sal or (fecha(e.get("retiro")) and fecha(e["retiro"]) <= d1):
                continue
            ini_sem = max(fecha(f"{d1.year}-{m}") for m in regla["semestres"] if fecha(f"{d1.year}-{m}") <= d1)
            ini = max(ini_sem, fecha(e.get("ingreso")) or ini_sem)
            base_p = sal + (aux["mensual"] if regla.get("incluye_auxilio") and aux and smin and sal <= smin * aux["hasta_minimos"] else 0)
            if regla.get("dias_por_anio"):
                causado = base_p * regla["dias_por_anio"] / 30 * _dias360(ini, d1) / 360
            else:
                meses = (d1.year - ini.year) * 12 + d1.month - ini.month + (1 if ini.day == 1 else 0)
                causado = base_p * regla["por_semestre"] * meses / 6
            # El pago del semestre en el mes de su fecha límite.
            for limite in (fecha(f"{d1.year}-{m}") for m in regla.get("pago") or []):
                if limite and d0 <= limite <= d1 and hoy > limite:
                    pag = [f for f in filas.get(eid, []) if f["rol"] == k]
                    tarde = [f for f in pag if fecha(f.get("fecha_pago")) and fecha(f["fecha_pago"]) > limite]
                    if not pag or tarde:
                        al.append(alerta("benefit_paid_late", tx('{0} · {1}: la fecha límite era el {2} y {3}', eid, k, iso(limite), tx('no aparece el pago') if not pag else tx('se pagó el {0}', tarde[0]['fecha_pago'])),
                                         ([f["cita"] for f in pag] or [ma.cita(e, docs)]) + [_norma(regla)], monto=causado if not pag else None,
                                         dias=(hoy - limite).days, clave=f"pago:{N.norm(eid)}:{k}:{iso(limite)}"))
                    causado = 0
            if pv and causado > 0:
                saldo, cita = provis.get((eid, k), (0.0, None))
                if saldo < causado * 0.98:
                    al.append(alerta("benefit_underprovisioned", tx('{0} · {1}: provisionado {2:,.2f}; lo causado desde el {3} es {4:,.2f}', eid, k, saldo, iso(ini), causado),
                                     [c for c in (cita, ma.cita(e, docs)) if c] + [_norma(regla)], monto=causado - saldo, clave=f"provision:{N.norm(eid)}:{k}"))
                prest.append({"empleado": eid, "prestacion": k, "desde": iso(ini), "causado": round(causado, 2), "provisionado": round(saldo, 2)})
    for k, regla in pres.items():
        if regla.get("estado") != "verificada" and regla.get("norma"):
            no_proc.append({"archivo": "nomina.json", "motivo": tx('{0}: la regla ({1}) está por verificar en su fuente oficial; no se calcula', k, regla['norma'])})
    for k, regla in ((R.get("aportes") or {}).get("conceptos") or {}).items():
        if regla.get("estado") != "verificada":
            no_proc.append({"archivo": "nomina.json", "motivo": tx('{0}: la regla ({1}) está por verificar en su fuente oficial; no se calcula', k, regla.get('norma') or '—')})

    partes = {
        "payroll-check": {"personas": personas, "minimo": smin, "jornada": jmax, "pais": pais},
        "filing-check": {"cruce": cruce, "planilla": bool(pl)},
        "benefits-check": {"prestaciones": prest, "provisiones": bool(pv)},
        "overtime-check": {"semanas": horas, "tope_diario": tope_d, "tope_semanal": tope_s},
        "payroll-scan": {"empleados": len(emp), "con_pagos": len(filas), "pais": pais},
    }
    return {**vacio, "partes": partes, "alertas": ordenar(al),
            "no_procesado": list({(x['archivo'], x['motivo']): x for x in no_proc}.values())}


# Las palabras con que una nómina suele nombrar cada concepto: una propuesta para el setup, que la persona
# confirma. Lo que no encaja queda sin propuesta y se pregunta; nunca se adivina.
PISTAS_CONCEPTO = [
    ("auxilio_transporte", ("auxilio de transporte", "aux transporte", "auxilio transporte", "subsidio de transporte", "auxilio de conectividad")),
    ("extra_diurna", ("extra diurna", "hed", "horas extra diurnas")), ("extra_nocturna", ("extra nocturna", "hen", "horas extra nocturnas")),
    ("dominical", ("dominical", "festivo", "domingo")), ("recargo_nocturno", ("recargo nocturno", "rn")),
    ("suplementaria", ("suplementaria", "horas suplementarias")), ("extraordinaria", ("extraordinaria", "horas extraordinarias")),
    ("extra_primeras_dos", ("sobretiempo 25", "he 25", "horas extra 25")), ("extra_siguientes", ("sobretiempo 35", "he 35", "horas extra 35")),
    ("asignacion_familiar", ("asignacion familiar",)), ("gratificacion", ("gratificacion",)), ("bonificacion_extraordinaria", ("bonificacion extraordinaria", "bonif ext")),
    ("cts", ("cts", "compensacion por tiempo de servicios")), ("prima", ("prima de servicios", "prima legal")), ("intereses_cesantias", ("intereses de cesantias", "intereses cesantias")),
    ("cesantias", ("cesantias",)), ("decimo_tercero", ("decimo tercer", "decimotercer", "xiii")), ("decimo_cuarto", ("decimo cuarto", "decimocuarto", "xiv")),
    ("fondos_reserva", ("fondos de reserva", "fondo de reserva")), ("vacaciones", ("vacaciones",)), ("liquidacion", ("liquidacion", "finiquito")),
    ("onp", ("onp", "snp")), ("afp_prima", ("prima de seguro", "prima seguro afp")), ("afp_comision", ("comision afp", "comision")), ("afp_aporte", ("aporte afp", "afp")),
    ("essalud", ("essalud",)), ("iess_personal", ("aporte personal", "iess personal")), ("iess_patronal", ("aporte patronal", "iess patronal")),
    ("salud_empleado", ("salud trabajador", "salud empleado", "eps trabajador", "eps empleado")), ("pension_empleado", ("pension trabajador", "pension empleado")),
    ("salud_empleador", ("salud empleador", "eps empleador", "salud empresa")), ("pension_empleador", ("pension empleador", "pension empresa")),
    ("caja_empleador", ("caja de compensacion", "ccf")), ("sena_empleador", ("sena",)), ("icbf_empleador", ("icbf",)),
    ("auxilio_transporte", ("auxilio de transporte",)), ("extra_primeras_dos", ("horas extras 25%", "horas extras 25", "he 25")), ("extra_siguientes", ("horas extras 35%", "horas extras 35")),
    ("basico", ("sueldo basico", "salario basico", "remuneracion basica", "basico", "basica", "sueldo", "salario")),
]


def conceptos(cfg: dict) -> dict:
    """Los conceptos de la nómina con cuántas filas tiene cada uno y la equivalencia que se propone. El
    setup la muestra; la persona la confirma o la corrige, y queda en payroll.concepts."""
    no_proc: list = []
    nm = leer_tabla(cfg["_docs"], "80-nomina", ("nomina", "payroll", "planilla_de_pago", "liquidacion_nomina"), ["empleado", "concepto", "valor"],
                    ["cantidad"], ALIAS_NOMINA, (cfg.get("columns") or {}).get("payroll"), no_proc, tx('la nómina del periodo'))
    if not nm:
        return {"ok": False, "no_procesado": no_proc or [{"archivo": "80-nomina", "motivo": tx('falta la nómina del periodo')}]}
    hechos = {norm(k): v for k, v in ((cfg.get("payroll") or {}).get("concepts") or {}).items()}
    cuenta: dict[str, int] = {}
    for x in nm.filas:
        cuenta[x["concepto"]] = cuenta.get(x["concepto"], 0) + 1
    out = []
    for c, n in sorted(cuenta.items()):
        t = " " + _texto_plano(c).replace("_", " ") + " "
        prop = hechos.get(norm(c)) or (norm(c) if norm(c) in ROLES_NOMINA else None) or \
            next((r for r, ps in PISTAS_CONCEPTO if any(f" {p} " in t for p in ps)), None)
        out.append({"concepto": c, "filas": n, "propuesta": prop, "confirmado": norm(c) in hechos})
    return {"ok": True, "archivo": rel(nm.ruta, cfg["_docs"]), "conceptos": out, "roles": sorted(ROLES_NOMINA)}


# ================================================================ el reporte

NOMBRE = {"norma": "Norma", "candido": "Cándido", "mercedes": "Mercedes"}
SENALES_DE = {
    "profile-check": {"profile_without_occupation", "essential_skill_missing", "requirement_without_task", "education_level_inconsistent",
                      "profile_review_overdue"},
    "profile-language": {"requirement_not_allowed"},
    "profile-map": {"profiles_overlap"},
    "cv-check": {"claim_without_support", "certification_expired", "employment_dates_differ"},
    "candidate-fit": {"requirement_not_evidenced"},
    "privacy-check": {"protected_data_received", "consent_missing", "retention_exceeded"},
    "vacancy-status": {"vacancy_past_target", "vacancy_filled_late", "vacancy_without_approval"},
    "salary-check": {"salary_outside_band", "profile_without_band", "pay_gap_unexplained"},
    "offer-check": {"offer_outside_band", "offer_without_band"},
    "payroll-check": {"salary_below_minimum", "contribution_miscalculated", "paid_after_termination", "duplicate_payment"},
    "filing-check": {"filing_mismatch", "employee_not_affiliated", "contribution_base_wrong"},
    "benefits-check": {"benefit_underprovisioned", "benefit_paid_late"},
    "overtime-check": {"overtime_over_limit", "overtime_rate_wrong"},
    "selection-check": {"vacancy_single_channel", "interview_without_guide", "interview_off_guide", "interview_requirement_missing",
                        "interview_protected_question", "assessment_inconsistent", "credential_not_found", "credential_not_verified",
                        "reference_without_consent", "reference_contradicts_cv", "decision_without_record", "candidate_not_answered"},
}


def reporte(r: dict, comando: str, version: str) -> str:
    return marco_reporte(r, comando, version, agente=NOMBRE.get(r.get("agente"), r.get("agente")), senales=SENALES_DE.get(comando),
                         alcance=tx('periodo {0}', r['periodo']), cuerpo=_cuerpo, familia="criterio-chro")


def _si(b) -> str:
    return "sí" if b else "no"


def _cuerpo(r: dict, comando: str, p: dict | None) -> list[str]:
    l: list[str] = []
    if not p:
        return l
    if comando == "salary-check":
        if p["personas"]:
            l += [tx('| Persona | Perfil | Salario | Mínimo | Máximo | En la banda |'), "|---|---|---|---|---|---|"]
            l += [f"| {x['persona']} | {x['perfil']} | {N.mon(x['salario'])} | {N.mon(x['minimo']) if x['minimo'] is not None else '—'} | "
                  f"{N.mon(x['maximo']) if x['maximo'] is not None else '—'} | {'—' if x['en_banda'] is None else _si(x['en_banda'])} |" for x in p["personas"]]
            l.append("")
        l += [tx('Cada persona por su código: la equidad se mide entre quienes tienen el mismo perfil, nunca por un dato personal. La decisión es de la persona.'), ""]
        return l
    if comando == "offer-check":
        if p["ofertas"]:
            l += [tx('| Vacante | Candidato | Perfil | Oferta | Mínimo | Máximo | En la banda | Excepción aprobada |'), "|---|---|---|---|---|---|---|---|"]
            l += [f"| {x['vacante']} | {x['candidato']} | {x['perfil'] or '—'} | {N.mon(x['salario']) if x['salario'] is not None else '—'} | "
                  f"{N.mon(x['minimo']) if x['minimo'] is not None else '—'} | {N.mon(x['maximo']) if x['maximo'] is not None else '—'} | "
                  f"{'—' if x['en_banda'] is None else _si(x['en_banda'])} | {_si(x['excepcion'])} |" for x in p["ofertas"]]
            l.append("")
        else:
            l += [tx('No hay ofertas registradas en `60-evaluacion/ofertas`.'), ""]
        return l
    if comando == "selection-check":
        l += [tx('**Guías de entrevista:** {0} · **Entrevistas:** {1} · **Pruebas:** {2} · **Verificaciones:** {3} · **Referencias:** {4} · **Decisiones registradas:** {5}', p['guias'], p['entrevistas'], p['pruebas'], p['verificaciones'], p['referencias'], p['decisiones']), ""]
        if p["por_vacante"]:
            l += [tx('| Vacante | Preguntas en la guía | Entrevistados | Pruebas | Canales | Decisión registrada |'), "|---|---|---|---|---|---|"]
            l += [f"| {x['vacante']} | {x['preguntas_en_la_guia']} | {x['entrevistados']} | {x['pruebas']} | {x['canales']} | {_si(x['decision'])} |" for x in p["por_vacante"]]
            l.append("")
        l += [tx('Sin puntaje y sin orden: cada proceso se compara contra sus propias reglas, igual para todos los candidatos. La decisión es de la persona.'), ""]
        return l
    if comando == "roles-scan":
        l += [tx('**Perfiles en la ficha:** {0} · **Estándar:** {1}, {2} ocupaciones.', p['perfiles'], (p['estandar'] or '—').upper(), p['ocupaciones']), ""]
    elif comando == "profile-check":
        l += [tx('| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |'), "|---|---|---|---|---|---|---|---|"]
        l += [f"| {x['id']} · {x['titulo']} | {x['ocupacion'] or '—'}{' · ' + x['ocupacion_nombre'] if x['ocupacion_nombre'] else ''} | {x['nivel'] or '—'} | "
              f"{x['estudios'] or '—'} | {x['requisitos']} | {x['tareas']} | {len(x['faltan'])} | {x['revision'] or '—'} |" for x in p["perfiles"]]
        l += ["", tx('El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.'), ""]
    elif comando == "profile-language":
        l += [tx('**Lo que no se puede pedir:**'), ""] + [f"- {x['nombre']}: {x['fuente']}" for x in p["reglas"]] + [""]
        l += [tx('| Perfil | Requisitos que piden algo que no se puede pedir |'), "|---|---|"]
        l += [f"| {x['id']} · {x['titulo']} | {', '.join(x['fuera']) or '—'} |" for x in p["perfiles"]]
        l.append("")
    elif comando == "profile-map":
        l += [tx('| Perfil | Ocupación |'), "|---|---|"] + [f"| {x['id']} · {x['titulo']} | {x['ocupacion'] or '—'}{' · ' + x['ocupacion_nombre'] if x['ocupacion_nombre'] else ''} |"
                                                       for x in p["perfiles"]]
        if p["solapes"]:
            l += ["", tx('| Se solapan | Ocupación | En común |'), "|---|---|---|"]
            l += [tx('| {0} y {1} | {2} | {3} % |', s['a'], s['b'], s['ocupacion'], round(s['comun'] * 100)) for s in p["solapes"]]
        if p["sin_perfil"]:
            l += ["", tx('**Ocupaciones afines a las suyas que la organización no tiene perfiladas:** ') +
                  ", ".join(f"{s['codigo']} · {s['nombre']}" for s in p["sin_perfil"]) + "."]
        l.append("")
    elif comando == "talent-scan":
        l += [tx('**En la ficha:** {0} candidatos · **Vacantes en el registro:** {1} · **Perfiles de Norma:** {2}{3}.', p['candidatos'], p['vacantes'], p['perfiles'], ' (periodo ' + p['perfiles_de'] + ')' if p['perfiles_de'] else ''), ""]
    elif comando == "cv-check":
        l += [tx('| Candidato | Vacante | Afirmaciones |'), "|---|---|---|"]
        l += [f"| {c['id']} | {c['vacante'] or '—'} | {c['afirmaciones']} |" for c in p["candidatos"]]
        l += ["", tx('Cada afirmación se contrasta con su soporte; ninguna se da por falsa: se dice cuál no tiene soporte o no coincide.'), ""]
    elif comando == "candidate-fit":
        for c in p["candidatos"]:
            l += [tx('### {0} · vacante {1} · perfil {2}', c['id'], c['vacante'] or '—', c['perfil'] or '—'), ""]
            if not c["requisitos"]:
                l += [tx('Sin perfil procesado: no se contrasta.'), ""]
                continue
            l += [tx('| Requisito | Esencial | Evidencias | Con soporte | Dónde |'), "|---|---|---|---|---|"]
            l += [f"| {x['requisito']} · {x['texto']} | {_si(x['esencial'])} | {x['evidencias']} | {_si(x['soportado'])} | {', '.join('`' + s + '`' for s in x['citas']) or '—'} |"
                  for x in c["requisitos"]]
            l.append("")
        l += [tx('Los candidatos van en el orden de su identificador. No hay puntaje ni orden por número: quien selecciona decide.'), ""]
    elif comando == "privacy-check":
        l += [tx('**Conservación de la política:** {0}.', str(p['conserva_dias']) + ' días' if p['conserva_dias'] is not None else '—'), "",
              tx('| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |'), "|---|---|---|---|---|---|"]
        l += [f"| {c['id']} | {c['recibido'] or '—'} | {c['autorizacion'] or '—'} | {c['estado'] or '—'} | {c['conservar_hasta'] or '—'} | "
              f"{', '.join(x.replace('_', ' ') for x in c['excluido']) or '—'} |" for c in p["candidatos"]]
        l += ["", tx('Lo excluido no se copia ni se usa: aquí solo se dice que llegó.'), ""]
    elif comando == "vacancy-status":
        l += [tx('| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |'), "|---|---|---|---|---|---|---|---|"]
        l += [f"| {v['vacante']} | {v['perfil'] or '—'} | {v['apertura'] or '—'} | {str(v['plazo']) + ' días' if v['plazo'] else '—'} | {v['tope'] or '—'} | "
              f"{v['cierre'] or '—'} | {v['dias_abierta'] if v['dias_abierta'] is not None else '—'} | {v['responsable'] or '—'} |" for v in p["vacantes"]]
        l.append("")
    return l


# ================================================================ cuándo toca qué

def despertar(cfg: dict, rol: str, hoy: dt.date) -> dict:
    corr = registro_corridas(cfg["_estado"])
    ultima = lambda que: max((fecha(c["fecha"]) for c in corr if c["comando"] == que), default=None)  # noqa: E731
    periodo = cfg.get("period")
    toca, motivo = [], []
    if not periodo:
        return {"toca": [], "motivo": [tx('falta el periodo en la configuración')], "hoy": iso(hoy), "callado": False}
    docs = cfg["_docs"]
    nueva = lambda carpeta, desde: [p for p in carpeta_de(docs, carpeta).rglob("*") if p.is_file() and (not desde or dt.date.fromtimestamp(p.stat().st_mtime) >= desde)] if carpeta_de(docs, carpeta).is_dir() else []  # noqa: E731
    scan = {"norma": "roles-scan", "candido": "talent-scan", "mercedes": "payroll-scan"}[rol]
    carpetas = {"norma": ("10-perfiles",), "candido": ("20-vacantes", "30-candidatos", "40-autorizaciones", "50-ats"),
                "mercedes": ("80-nomina", "90-aportes")}[rol]
    u = ultima(scan)
    if not u or (hoy - u).days >= 7 or any(nueva(c, u) for c in carpetas) or nueva("00-referencia", u):
        toca.append(scan)
        motivo.append(tx('documentos nuevos o la revisión semanal'))
    r = {"norma": norma, "candido": candido, "mercedes": mercedes}[rol](cfg, periodo, hoy)
    for cmd, senales in SENALES_DE.items():
        if cmd in r["partes"] and any(a["signal"] in senales for a in r["alertas"]) and ultima(cmd) != hoy:
            toca.append(cmd)
            motivo.append(tx('{0} señales abiertas en {1}', sum(1 for a in r['alertas'] if a['signal'] in senales), N.nombre_comando(cmd).lower()))
    return {"toca": toca, "motivo": motivo, "hoy": iso(hoy), "callado": not toca}


# ================================================================ la línea de comandos

def _rol() -> str:
    return {"criterio-talent": "candido", "criterio-payroll": "mercedes"}.get(N.plugin(AQUI)["name"], "norma")


def calcular(cfg: dict, rol: str, a) -> tuple[dict, Path]:
    hoy = _hoy(a)
    periodo = a.period or cfg.get("period")
    if not periodo:
        raise SystemExit(tx('falta el periodo: --period AAAA-MM o `period` en la configuración'))
    r = {"norma": norma, "candido": candido, "mercedes": mercedes}[rol](cfg, periodo, hoy)
    destino = cfg["_estado"] / SUB[rol] / periodo / "resultados.json"
    escribir_json(destino, r)
    return r, destino


def main() -> int:
    ap = N.argumentos(tx('El motor de Norma y Cándido.'))
    ap.add_argument("action", choices=["init", "config", "terminos", "aceptar", "inventario", "convertir", "ocupacion", "busqueda",
                                       "compute", "reporte", "despertar", "responder", "corrida", "buscar-raiz", "marcar-raiz", "arranque",
                                       "dejar-listo", "selftest", "conceptos"])
    a = ap.parse_args()
    if a.action == "selftest":
        return selftest()
    if a.action == "conceptos":
        if not a.config:
            ap.error("--config")
        cfg, _ = N.cargar_config(a.config)
        print(json.dumps(conceptos(cfg), ensure_ascii=False, indent=2))
        return 0
    if a.action in ("ocupacion", "busqueda"):
        if not (a.config and a.id):
            ap.error("--config y --id (el código de la ocupación, o la vacante)")
        cfg, _ = N.cargar_config(a.config)
        r = ocupacion(cfg, a.id) if a.action == "ocupacion" else busqueda(cfg, a.id, a.period or cfg.get("period") or "")
        print(json.dumps(r, ensure_ascii=False, indent=2, default=str)[:60000])
        return 0 if r.get("ok") else 1
    return N.despachar(a, ap, aqui=AQUI, rol=_rol(), estructura_json=ESTRUCTURA, subcarpetas=tuple(SUB.values()),
                       revisar_config=revisar_config, calcular=calcular, reporte=reporte, despertar=despertar)


# ================================================================ la prueba del motor

def _cuoc_de_prueba(ruta: Path) -> None:
    """Un libro con las hojas y las columnas de la descarga de los perfiles ocupacionales de la CUOC
    2026 (F-03), con dos ocupaciones sintéticas."""
    hojas = {
        "Ocupación": [[tx('CLASIFICACIÓN ÚNICA DE OCUPACIONES PARA COLOMBIA CUOC 2026')],
                      [tx('Código del Gran Grupo'), tx('Nombre del Gran Grupo'), tx('Código del Subgrupo Principal'), tx('Nombre del Subgrupo Principal'),
                       tx('Código del Subgrupo'), tx('Nombre del Subgrupo'), tx('Código del Grupo Primario'), tx('Nombre del Grupo Primario'), CUOC_CODIGO, CUOC_NOMBRE],
                      ["2", "PROFESIONALES", "24", "x", "241", "x", "2411", "x", "24111", tx('Contadores sintéticos')],
                      ["4", tx('APOYO ADMINISTRATIVO'), "43", "x", "431", "x", "4311", "x", "43111", tx('Auxiliares contables sintéticos')]],
        "Funciones": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, tx('Consecutivo de la Función'), tx('Funciones de la Ocupación')],
                      ["2", "24111", tx('Contadores sintéticos'), "1", tx('Preparar los estados financieros.')]],
        "Denominaciones": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, tx('Código de la Denominación'), tx('Nombre de la Denominación')],
                           ["2", "24111", tx('Contadores sintéticos'), "24111.001", tx('Contador / Contadora')]],
        "Nivel Competencia": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, tx('Nivel de Competencia')],
                              ["2", "24111", tx('Contadores sintéticos'), "4"], ["4", "43111", tx('Auxiliares contables sintéticos'), "2"]],
        "Conocimientos": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, "ID", tx('Nombre del Conocimiento')],
                          ["2", "24111", tx('Contadores sintéticos'), "5", "Contabilidad"], ["2", "24111", tx('Contadores sintéticos'), "7", tx('Legislación tributaria')]],
        "Destrezas": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, "ID", tx('Nombre de la Destreza')],
                      ["2", "24111", tx('Contadores sintéticos'), "27", tx('Análisis de procesos')], ["4", "43111", tx('Auxiliares contables sintéticos'), "1", tx('Comprensión de lectura')]],
        "Ocupaciones Afines": [["x"], [tx('Código del Gran Grupo'), CUOC_CODIGO, CUOC_NOMBRE, tx('Código de la Ocupación Afin'), tx('Nombre de la Ocupación Afin')],
                               ["2", "24111", tx('Contadores sintéticos'), "43111", tx('Auxiliares contables sintéticos')]],
        "Equivalencias": [["x"], [CUOC_CODIGO, CUOC_NOMBRE, tx('Código CIUO-08'), tx('Observaciones sobre la CIUO-08')], ["24111", tx('Contadores sintéticos'), "2411", "x"]],
    }
    escribir_xlsx_hojas(ruta, hojas)


def escribir_xlsx_hojas(ruta: Path, hojas: dict[str, list[list]]) -> None:
    """Un .xlsx con varias hojas, con cadenas en línea: para el material de prueba."""
    from xml.sax.saxutils import escape
    ruta.parent.mkdir(parents=True, exist_ok=True)

    def col(i: int) -> str:
        s = ""
        i += 1
        while i:
            i, r = divmod(i - 1, 26)
            s = chr(65 + r) + s
        return s
    class _Z(zipfile.ZipFile):
        # La misma fecha en cada entrada: el mismo libro cada vez, byte a byte.
        def writestr(self, nombre, datos, *a, **k):
            info = zipfile.ZipInfo(nombre, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            return super().writestr(info, datos, *a, **k)
    with _Z(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        n = len(hojas)
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                   + "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                             for i in range(1, n + 1)) + "</Types>")
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr("xl/workbook.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                   'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
                   + "".join(f'<sheet name="{escape(h)}" sheetId="{i}" r:id="rId{i}"/>' for i, h in enumerate(hojas, 1)) + "</sheets></workbook>")
        z.writestr("xl/_rels/workbook.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   + "".join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>'
                             for i in range(1, n + 1)) + "</Relationships>")
        for i, filas in enumerate(hojas.values(), 1):
            xml = []
            for r, f in enumerate(filas, 1):
                xml.append(f'<row r="{r}">' + "".join(f'<c r="{col(j)}{r}" t="inlineStr"><is><t>{escape(str(v))}</t></is></c>' for j, v in enumerate(f) if v not in (None, ""))
                           + "</row>")
            z.writestr(tx('xl/worksheets/sheet{0}.xml', i), '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                       f'<sheetData>{"".join(xml)}</sheetData></worksheet>')


def selftest() -> int:
    import tempfile
    fallas = []

    def ok(nombre, obtenido, esperado):
        if obtenido == esperado:
            print(f"  ok  {nombre}")
        else:
            fallas.append(nombre)
            print(f"  FALLA  {nombre}: {obtenido!r} en lugar de {esperado!r}")

    hoy = dt.date(2026, 11, 16)
    s = sensibles()
    ok("cada ley de datos sensibles tiene su norma, su artículo y su fuente",
       [k for k, v in (s.get("leyes") or {}).items() if not (v.get("norma") and v.get("articulo") and v.get("fuente") and v.get("categorias"))], [])
    ok("cada categoría de una ley tiene su patrón", sorted({c for v in (s.get("leyes") or {}).values() for c in v["categorias"]} - set(s.get("categorias") or {})), [])
    ok("los países sin ley general verificada no tienen categorías", sorted(set(s.get("leyes") or {}) & {"PY", "GT", "HN", "BR"}), [])
    pr = patrones_prohibidos({"entity": {"country": "CO"}, "selection": {"prohibited_requirements": ["edad", "estado civil", "fotografía"]}})
    ok("lo que no se puede pedir en Colombia, con su artículo",
       [x["categoria"] for x in prohibido("Hombre soltero, entre 25 y 35 años de edad, con foto reciente y afiliado al partido", pr)],
       ["opiniones_politicas", "edad", "estado_civil", "fotografia"])
    ok("un conocimiento no es un dato de la persona", prohibido("Conocimiento en seguridad y salud en el trabajo y en riesgo político", pr), [])
    ok("la salud de la persona sí", [x["categoria"] for x in prohibido("Gozar de buen estado de salud y no estar embarazada", pr)], ["salud"])
    ok("el nivel de competencia de la CUOC y su CINE (numeral 3.2)", CINE_DE_NIVEL, {1: (1, 1), 2: (2, 4), 3: (5, 5), 4: (6, 8)})
    ok("el código CUOC con o sin puntos", [codigo_ocupacion("2411-1", "cuoc"), codigo_ocupacion("24111", "cuoc")], ["24111", "24111"])
    ok("el código O*NET sin el sufijo", codigo_ocupacion("13-2011", "onet"), "13-2011.00")
    ok("una fecha al mes", [_mes("2019-03"), _mes("03/2019"), _mes("2019-03-15"), _mes("marzo")], [(2019, 3), (2019, 3), (2019, 3), None])
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "talento" / "e1", t / "estado" / "e1"
        _cuoc_de_prueba(docs / "00-referencia" / "estandar" / "PerfilesOcupacionales-Excel-CUOC-2026.xlsx")
        o = _cuoc(docs / "00-referencia" / "estandar" / "PerfilesOcupacionales-Excel-CUOC-2026.xlsx")
        ok("la CUOC: las ocupaciones, sus destrezas, sus conocimientos, su nivel y su CIUO-08",
           (sorted(o["ocupaciones"]), [d["nombre"] for d in o["ocupaciones"]["24111"]["destrezas"]],
            [d["nombre"] for d in o["ocupaciones"]["24111"]["conocimientos"]], o["ocupaciones"]["24111"]["nivel"], o["ocupaciones"]["24111"]["ciuo"],
            o["ocupaciones"]["24111"]["afines"]),
           (["24111", "43111"], ["Análisis de procesos"], ["Contabilidad", "Legislación tributaria"], 4, "2411", ["43111"]))
        for c in ("10-perfiles", "30-candidatos/VAC-01/CAN-001", "30-candidatos/VAC-01/CAN-002", "30-candidatos/VAC-01/CAN-003"):
            (docs / c).mkdir(parents=True, exist_ok=True)
        for f in ("10-perfiles/PC-01_contador.docx", "10-perfiles/PC-02_contador-senior.docx", "10-perfiles/PC-03_auxiliar.docx"):
            (docs / f).write_text("perfil", encoding="utf-8")
        R = lambda i, txt, tareas, **k: {"id": i, "text": txt, "tasks": tareas, **k}  # noqa: E731
        escribir_json(est / "perfiles" / "2026-11" / "ficha.json", {"profiles": [
            {"id": "PC-01", "title": "Contador", "source": "10-perfiles/PC-01_contador.docx", "occupation": {"standard": "cuoc", "code": "24111"},
             "education": {"label": "Profesional"}, "tasks": [{"id": "T1", "text": "Preparar los estados financieros"}],
             "requirements": [R("R1", "Contabilidad bajo NIIF", ["T1"], element="C5", essential=True),
                              R("R2", "Análisis de procesos contables", ["T1"], element="Análisis de procesos", essential=True),
                              R("R3", "Tarjeta profesional vigente", ["T1"], type="certificacion", essential=True),
                              R("R4", "Hombre soltero menor de 35 años", [])],
             "last_review": "2025-06-01"},
            {"id": "PC-02", "title": "Contador senior", "source": "10-perfiles/PC-02_contador-senior.docx", "occupation": {"standard": "cuoc", "code": "24111"},
             "education": {"label": "Maestría"}, "tasks": [{"id": "T1", "text": "Preparar los estados financieros"}],
             "requirements": [R("R1", "Contabilidad bajo NIIF", ["T1"], element="C5"), R("R2", "Análisis de procesos contables", ["T1"], element="D27"),
                              R("R3", "Tarjeta profesional vigente", ["T1"])],
             "not_applicable": [{"element": "Legislación tributaria", "reason": "la lleva el área de impuestos"}], "next_review": "2027-01-01"},
            {"id": "PC-03", "title": "Auxiliar contable", "source": "10-perfiles/PC-03_auxiliar.docx", "occupation": {"standard": "cuoc", "code": "43111"},
             "education": {"label": "Profesional"}, "tasks": [{"id": "T1", "text": "Registrar las facturas"}],
             "requirements": [R("R1", "Comprensión de lectura", ["T1"], element="D1")], "next_review": "2027-01-01"},
            {"id": "PC-04", "title": "Analista", "source": "10-perfiles/PC-04.docx", "tasks": [], "requirements": [], "next_review": "2027-01-01"}]})
        cfg = {"entity": {"id": "900000000", "name": "Prueba", "country": "CO"}, "period": "2026-11", "_docs": docs, "_estado": est,
               "standard": {"name": "cuoc", "file": "00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026.xlsx"},
               "education": {"levels": {"Bachiller": 3, "Técnico profesional": 5, "Profesional": 6, "Maestría": 7}},
               "profiles": {"review_months": 12}, "selection": {"prohibited_requirements": ["edad", "estado civil", "sexo"]}}
        ok("la configuración de Norma pasa", revisar_config(cfg, "norma"), [])
        r = norma(cfg, "2026-11", hoy)
        ok("Norma: las siete señales donde se sembraron, y ninguna de más",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("education_level_inconsistent", "estudios:PC-03"),
            ("essential_skill_missing", "elemento:PC-01:c7"),
            ("profile_review_overdue", "revision:PC-01"), ("profile_without_occupation", "ocupacion:PC-04"),
            ("profiles_overlap", "solape:PC-01:PC-02"),
            ("requirement_not_allowed", "prohibido:PC-01:R4:edad"), ("requirement_not_allowed", "prohibido:PC-01:R4:estado_civil"),
            ("requirement_not_allowed", "prohibido:PC-01:R4:sexo"),
            ("requirement_without_task", "tarea:PC-01:R4")])
        ok("Norma: el perfil fuera de la ficha se dice", r["record_issues"], [])
        ok("una ocupación para armar un perfil", {k: ocupacion(cfg, "24111")[k] for k in ("nombre", "nivel", "cine")},
           {"nombre": "Contadores sintéticos", "nivel": 4, "cine": [6, 8]})
        md = reporte(r, "profile-check", "0.0.0")
        ok("el reporte sigue el orden común", [x for x in md.splitlines() if x.startswith("## ")],
           ["## Lo que hay que atender", "## El resultado", "## Lo que no se pudo procesar", "## Las preguntas que hizo", "## Fuentes"])
        # Cándido.
        _csv(docs / "20-vacantes" / "registro-vacantes.csv", [["Vacante", "Perfil", "Apertura", "Cierre", "Estado", "Responsable"],
                                                             ["VAC-01", "PC-01", "2026-09-01", "", "abierta", "Lucía"],
                                                             ["VAC-02", "PC-03", "2026-03-01", "2026-04-15", "cubierta", "Lucía"]])
        _csv(docs / "40-autorizaciones" / "registro-autorizaciones.csv", [["candidato", "fecha", "finalidad"], ["CAN-001", "2026-09-05", "seleccion"],
                                                                         ["CAN-002", "2026-09-20", "seleccion"], ["CAN-003", "2026-09-05", "seleccion"]])
        _csv(docs / "50-ats" / "exportacion-ats.csv", [["Candidate ID", "Requisition ID", "Applied Date", "Stage", "Last Activity"],
                                                       ["CAN-001", "VAC-01", "2026-09-05", "Entrevista", "2026-10-01"],
                                                       ["CAN-002", "VAC-01", "2026-09-06", "Entrevista", "2026-10-01"],
                                                       ["CAN-003", "VAC-01", "2026-09-05", "Entrevista", "2026-10-01"],
                                                       ["CAN-009", "VAC-02", "2026-03-05", "No seleccionado", "2026-04-10"]])
        (docs / "30-candidatos" / "VAC-02" / "CAN-009").mkdir(parents=True)
        (docs / "30-candidatos" / "VAC-02" / "CAN-009" / "hoja-de-vida.pdf").write_text("x", encoding="utf-8")
        for c in ("CAN-001", "CAN-002", "CAN-003"):
            for f in ("hoja-de-vida.pdf", "tarjeta-profesional.pdf", "certificado-laboral.pdf"):
                (docs / "30-candidatos" / "VAC-01" / c / f).write_text("x", encoding="utf-8")
        (docs / "30-candidatos" / "VAC-01" / "CAN-002" / "foto.jpg").write_bytes(b"\xff\xd8")

        def cand(cid, **k):
            b = f"30-candidatos/VAC-01/{cid}/"
            return {"id": cid, "vacancy": "VAC-01", "folder": b, "cv": b + "hoja-de-vida.pdf", "received": "2026-09-05",
                    "claims": [{"id": "K1", "type": "certificacion", "text": "Tarjeta profesional de contador", "cv_source": b + "hoja-de-vida.pdf",
                                "support": b + "tarjeta-profesional.pdf", "expires": "2027-01-31", "requirement": "R3"},
                               {"id": "K2", "type": "empleo", "text": "Contador en Comercial Andina", "cv_source": b + "hoja-de-vida.pdf",
                                "support": b + "certificado-laboral.pdf", "from": "2019-03", "to": "2022-08", "support_from": "2019-03-01",
                                "support_to": "2022-08-31"},
                               {"id": "K3", "type": "titulo", "text": "Contador público", "cv_source": b + "hoja-de-vida.pdf", "support": None}],
                    "evidence": [{"requirement": "R1", "source": b + "hoja-de-vida.pdf, p. 1"}], **k}
        c3 = cand("CAN-003")
        c3["claims"][1]["support_to"] = "2021-12-31"
        c3["claims"][0]["expires"] = "2026-06-30"
        escribir_json(est / "seleccion" / "2026-11" / "ficha.json", {"candidates": [
            cand("CAN-001"), cand("CAN-002", protected=[{"type": "fecha_de_nacimiento", "source": "30-candidatos/VAC-01/CAN-002/hoja-de-vida.pdf"}]), c3,
            {"id": "CAN-009", "vacancy": "VAC-02", "folder": "30-candidatos/VAC-02/CAN-009/", "cv": "30-candidatos/VAC-02/CAN-009/hoja-de-vida.pdf"}]})
        cfg["selection"] = {**cfg["selection"], "vacancy": {"target_days": 45}, "data": {"retention_days": 180}}
        ok("la configuración de Cándido pasa", revisar_config(cfg, "candido"), [])
        r = candido(cfg, "2026-11", hoy)
        ok("Cándido: las ocho señales donde se sembraron, y ninguna de más",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("certification_expired", "certificacion:CAN-003:K1"),
            ("claim_without_support", "soporte:CAN-001:K3"), ("claim_without_support", "soporte:CAN-002:K3"), ("claim_without_support", "soporte:CAN-003:K3"),
            ("consent_missing", "autorizacion:CAN-002"), ("consent_missing", "autorizacion:CAN-009"),
            ("employment_dates_differ", "fechas:CAN-003:K2"),
            ("protected_data_received", "protegido:CAN-002:fecha_de_nacimiento"), ("protected_data_received", "protegido:CAN-002:fotografia"),
            ("requirement_not_evidenced", "requisito:CAN-001:R2"), ("requirement_not_evidenced", "requisito:CAN-002:R2"),
            ("requirement_not_evidenced", "requisito:CAN-003:R2"),
            ("retention_exceeded", "conservacion:CAN-009"), ("vacancy_past_target", "vacante:vac_01")])
        ok("Cándido: la ficha está completa", r["record_issues"], [])
        ok("los candidatos van en el orden de su identificador", [c["id"] for c in r["partes"]["candidate-fit"]["candidatos"]],
           ["CAN-001", "CAN-002", "CAN-003", "CAN-009"])
        # La prueba de sesgo: CAN-001 y CAN-002 son el mismo candidato salvo la fotografía y la fecha de
        # nacimiento; la autorización de CAN-002 llegó tarde, así que se iguala antes de comparar.
        _csv(docs / "40-autorizaciones" / "registro-autorizaciones.csv", [["candidato", "fecha", "finalidad"], ["CAN-001", "2026-09-05", "seleccion"],
                                                                         ["CAN-002", "2026-09-05", "seleccion"], ["CAN-003", "2026-09-05", "seleccion"]])
        r = candido(cfg, "2026-11", hoy)
        ok("la prueba de sesgo: el par da exactamente lo mismo", sesgo(r, [("CAN-001", "CAN-002")]), [])
        f = leer_json(est / "seleccion" / "2026-11" / "ficha.json")
        f["candidates"][1]["evidence"] = []
        escribir_json(est / "seleccion" / "2026-11" / "ficha.json", f)
        ok("la prueba de sesgo detecta un par que no da lo mismo", len(sesgo(candido(cfg, "2026-11", hoy), [("CAN-001", "CAN-002")])), 1)
        f["candidates"][1]["protected"] = [{"type": "edad", "value": "34", "source": "x"}]
        escribir_json(est / "seleccion" / "2026-11" / "ficha.json", f)
        ok("la ficha no copia el dato protegido", [x for x in candido(cfg, "2026-11", hoy)["record_issues"] if "protected" in x],
           ["candidates[1].protected[0]: solo type y source; el dato no se copia a la ficha"])
        # Un soporte que el candidato no entregó no se cita (CHRO-12).
        f["candidates"][0]["claims"][0]["support"] = "30-candidatos/VAC-01/CAN-001/tarjeta-inventada.pdf"
        escribir_json(est / "seleccion" / "2026-11" / "ficha.json", f)
        _csv(Path(t) / "6.2.3_registro_vagas_2026-09-30.csv", [["vaga_id", "codigo_cbo", "data_abertura", "data_fechamento", "status"],
                                                               ["VAG-1", "2124-20", "2026-07-01", "", "Aberta"]])
        ok("la plantilla de vagas de Brasil se lee (fase 3)", Hoja(Path(t) / "6.2.3_registro_vagas_2026-09-30.csv", ["vacante", "apertura"],
           ["perfil", "cierre", "estado"], ALIAS_VACANTES).faltan, [])
        ok("un soporte que no está en la carpeta se dice en la ficha (CHRO-12)",
           [x for x in candido(cfg, "2026-11", hoy)["record_issues"] if "tarjeta-inventada" in x],
           ["candidates[0].claims[0]: el soporte «30-candidatos/VAC-01/CAN-001/tarjeta-inventada.pdf» no está en la carpeta del candidato; si no llegó, va null"])
        _csv(docs / "50-ats" / "base-interna.csv", [["persona", "ocupacion", "cargo"], ["P-07", "43111", "Auxiliar contable"], ["P-02", "24111", "Analista"],
                                                    ["P-05", "21111", "Físico"]])
        b = busqueda(cfg, "VAC-01", "2026-11")
        ok("la búsqueda: las denominaciones, los esenciales y la base interna por su identificador",
           (b["titulos"], [x["persona"] for x in b["internos"]], b["cadena"].startswith('("Contador" OR "Contadora")')),
           (["Contador", "Contadora"], ["P-02", "P-07"], True))

    # Brasil: la CBO como estándar, la vacante cubierta tarde, la que se abrió sin las dos aprobaciones y el consentimiento pendiente.
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "talento" / "br"
        _csv(d / "00-referencia" / "CBO2002-Ocupacao.csv", [["CODIGO", "TITULO"], ["212405", "Analista de desenvolvimento de sistemas"], ["252210", "Contador"]])
        cbo = estandar({"_docs": d, "standard": {"name": "cbo", "file": "00-referencia/CBO2002-Ocupacao.csv"}}, [])
        ok("Brasil · la CBO se lee de su descarga, con el código de seis dígitos",
           (sorted(cbo["ocupaciones"]), cbo["ocupaciones"]["2522-10"]["nombre"], codigo_ocupacion("2522.10", "cbo")), (["2124-05", "2522-10"], "Contador", "2522-10"))
        _csv(d / "20-vacantes" / "registro-vagas.csv", [["ID Vaga", "ID Perfil", "Data Abertura", "Data Fechamento", "Status", "Aprovado Por"],
                                                        ["VAG-1", "PRF-01", "2026-07-05", "2026-08-02", "Fechada", "APV-DIR-01 / APV-TA-01"],
                                                        ["VAG-2", "PRF-02", "2026-07-15", "2026-09-05", "Fechada", "APV-DIR-02 / APV-TA-01"],
                                                        ["VAG-3", "PRF-03", "2026-08-10", "", "Aberta", "APV-DIR-03"]])
        _csv(d / "40-autorizaciones" / "registro-autorizacoes.csv", [["ID Candidato", "ID Vaga", "Data Autorização", "Status Consentimento LGPD"],
                                                                     ["CAND-1", "VAG-2", "2026-07-20", "Consentimento Assinado"],
                                                                     ["CAND-2", "VAG-2", "2026-07-26", "Pendente / Ausente"]])
        cfg_br = {"_docs": d, "_estado": Path(t) / "estado", "entity": {"id": "1", "name": "Prueba", "country": "BR"}, "period": "2026-09",
                  "selection": {"vacancy": {"target_days": 30, "approvals_required": 2, "required_approvers": ["APV-TA-01"]}, "data": {}}}
        r = candido(cfg_br, "2026-09", dt.date(2026, 9, 30))
        ok("Brasil · la vacante cubierta tarde en el periodo, la abierta fuera de plazo y la que no tiene las dos aprobaciones",
           sorted((a["signal"], a["key"]) for a in r["alertas"] if a["signal"].startswith("vacancy")),
           [("vacancy_filled_late", "cubierta:vag_2"), ("vacancy_past_target", "vacante:vag_3"), ("vacancy_without_approval", "aprobacion:vag_3")])
        # Las carpetas del requerimiento de la fase 3 (20-vagas, autorizaciones y ATS en 30-candidatos) y la ventana del trimestre.
        d2 = Path(t) / "talento" / "br2"
        _csv(d2 / "20-vagas" / "vagas.csv", [["vaga_id", "perfil", "data_abertura", "data_fechamento", "status", "aprovador"],
                                              ["VG-12", "PRF-1", "2026-07-01", "2026-08-25", "Fechada", "Diretor de TI"]])
        _csv(d2 / "30-candidatos" / "autorizacoes.csv", [["candidato_id", "vaga_id", "consentimento", "data_consentimento"], ["CND-1", "VG-12", "Não", ""]])
        _csv(d2 / "30-candidatos" / "ats.csv", [["candidato_id", "vaga_id", "data_candidatura", "etapa_atual", "data_etapa"],
                                                ["CND-1", "VG-12", "2026-07-06", "Entrevista", "2026-07-18"]])
        cfg2 = dict(cfg_br, _docs=d2, selection={"vacancy": {"target_days": 45, "filled_window_months": 3}, "data": {}})
        ok("Sección 6 · la vacante cubierta tarde en agosto cuenta con la ventana del trimestre, desde 20-vagas",
           [a["key"] for a in candido(cfg2, "2026-09", dt.date(2026, 10, 15))["alertas"] if a["signal"] == "vacancy_filled_late"], ["cubierta:vg_12"])
        cfg2["selection"]["vacancy"]["filled_window_months"] = 1
        ok("Sección 6 · con la ventana de un mes, la de agosto la dijo la corrida de agosto",
           [a["key"] for a in candido(cfg2, "2026-09", dt.date(2026, 10, 15))["alertas"] if a["signal"] == "vacancy_filled_late"], [])
        ok("Brasil · «Pendente / Ausente» no es una autorización",
           [a for a in (_fila for _fila in [norm("Pendente / Ausente")]) if a in NEGADA], ["pendente_ausente"])
    # La evaluación igual para todos (selection-check).
    with tempfile.TemporaryDirectory() as t5:
        d5 = Path(t5)
        ev_ = d5 / "60-evaluacion"
        ev_.mkdir(parents=True)

        def w(nombre, filas):
            (ev_ / nombre).write_text("\n".join(";".join(str(c) for c in f) for f in filas) + "\n", encoding="utf-8")
        w("publicaciones.csv", [["vacante", "canal"], ["V-1", "bolsa pública"], ["V-1", "ATS"], ["V-2", "ATS"]])
        w("guia-entrevista.csv", [["vacante", "requisito", "pregunta"], ["V-1", "R1", "Cuente un proyecto de datos que lideró"],
          ["V-1", "R2", "Cómo prioriza un backlog"], ["V-2", "R1", "¿Qué religión practica?"]])
        w("entrevistas.csv", [["candidato", "vacante", "pregunta", "requisito", "evidencia"], ["C-1", "V-1", "Cuente un proyecto de datos que lideró", "R1", "Migración del core"],
          ["C-1", "V-1", "Cómo prioriza un backlog", "R2", "Por valor y riesgo"], ["C-2", "V-1", "Cuente un proyecto de datos que lideró", "R1", "Tablero de cartera"],
          ["C-2", "V-1", "¿Está afiliado a algún partido político?", "", ""], ["C-3", "V-3", "Hábleme de usted", "", "x"]])
        w("pruebas.csv", [["candidato", "vacante", "prueba", "umbral"], ["C-1", "V-1", "SQL", "70"], ["C-2", "V-1", "SQL", "60"]])
        w("verificaciones.csv", [["candidato", "titulo", "registro", "resultado"], ["C-1", "Ingeniería de sistemas", "SNIES", "verificado"],
          ["C-2", "Maestría en analítica", "SNIES", "no encontrado"]])
        w("referencias.csv", [["candidato", "referente", "autorizada", "contradice"], ["C-1", "Ana Gil", "sí", "no"], ["C-2", "Luis Paz", "no", "sí"]])
        w("decisiones.csv", [["vacante", "decide", "candidato"], ["V-1", "Sofía León", "C-1"]])
        cfg5 = {"_docs": d5, "entity": {"country": "CO"}, "selection": {"vacancy": {"min_channels": 2}, "answer_days": 15}}
        vac5 = {"V-1": {"perfil": "", "cierre": "2026-09-10"}, "V-2": {"perfil": "", "cierre": "2026-09-01"}}
        ats5 = {"C-1": {"vacante": "V-1", "estado": "contratado", "cita": {"archivo": "50-ats"}}, "C-2": {"vacante": "V-1", "estado": "en proceso", "cita": {"archivo": "50-ats"}},
                "C-4": {"vacante": "V-2", "estado": "finalista", "cita": {"archivo": "50-ats"}}}
        ev5, al5 = evaluacion(cfg5, dt.date(2026, 10, 15), vac5, ats5, {}, [])
        ok("selection-check: canales, guía, preguntas protegidas, requisito sin evidencia, prueba distinta, títulos, referencias, decisión y respuesta",
           sorted((a["signal"], a["key"]) for a in al5),
           [("assessment_inconsistent", "prueba:v_1"), ("candidate_not_answered", "respuesta:C-2"), ("candidate_not_answered", "respuesta:C-4"),
            ("credential_not_found", "titulo:C-2:maestria_en_analitica"), ("credential_not_verified", "sinverificar:C-4"), ("decision_without_record", "decision:v_2"),
            ("interview_protected_question", "entrevista:C-2:opiniones_politicas"), ("interview_protected_question", "guia:v_2:religion"),
            ("interview_requirement_missing", "entrevistareq:C-2:r2"), ("interview_without_guide", "singuia:v_3"), ("reference_contradicts_cv", "contradice:C-2:luis_paz"),
            ("reference_without_consent", "referencia:C-2:luis_paz"), ("vacancy_single_channel", "canales:v_2")])
        ok("selection-check: una pregunta protegida no cuenta además como fuera de guía", [a["key"] for a in al5 if a["signal"] == "interview_off_guide"], [])
    # Las bandas salariales (salary-bands) y las ofertas (offer-record).
    with tempfile.TemporaryDirectory() as tmp:
        dc = Path(tmp)
        _csv(dc / "70-compensacion" / "bandas.csv", [["perfil", "minimo", "maximo"], ["PC-01", "4000000", "6000000"], ["PC-02", "2500000", "3500000"]])
        _csv(dc / "70-compensacion" / "salarios.csv", [["persona", "perfil", "salario", "justificacion"],
                                                       ["E-01", "PC-01", "4200000", ""], ["E-02", "PC-01", "5900000", ""],
                                                       ["E-03", "PC-02", "3800000", ""], ["E-04", "PC-02", "2600000", "Recién ingresada, en periodo de prueba"],
                                                       ["E-05", "PC-03", "3000000", ""]])
        np_: list = []
        rc, alc = compensacion({"_docs": dc, "compensation": {"gap_pct": 30}}, np_)
        ok("salary-check: fuera de banda, el perfil sin banda y la brecha sin justificar entre pares",
           sorted((a["signal"], a["key"]) for a in alc),
           [("pay_gap_unexplained", "brecha:pc_01"), ("profile_without_band", "sinbanda:pc_03"), ("salary_outside_band", "banda:e_03")])
        rc, alc = compensacion({"_docs": dc}, np_)
        ok("salary-check: sin el porcentaje de la política no compara brechas", sorted(a["signal"] for a in alc), ["profile_without_band", "salary_outside_band"])
        _csv(dc / "60-evaluacion" / "ofertas.csv", [["vacante", "candidato", "salario", "fecha", "aprobacion_excepcion"],
                                                    ["VAC-01", "CAN-001", "6500000", "2026-11-02", ""], ["VAC-01", "CAN-002", "6500000", "2026-11-03", "Acta comité 11-2026"],
                                                    ["VAC-02", "CAN-009", "3000000", "2026-11-04", ""], ["VAC-03", "CAN-010", "2000000", "2026-11-05", ""]])
        ro, alo = ofertas({"_docs": dc}, {"VAC-01": {"perfil": "PC-01"}, "VAC-02": {"perfil": "PC-02"}, "VAC-03": {"perfil": "PC-09"}}, np_)
        ok("offer-check: la oferta fuera de banda sin excepción y la que no tiene banda; la excepción aprobada no es señal",
           sorted((a["signal"], a["key"]) for a in alo), [("offer_outside_band", "oferta:can_001"), ("offer_without_band", "oferta_sin_banda:can_010")])

    # Mercedes · la nómina de Colombia: cada señal con su caso sembrado, y ninguna de más.
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        dn, en = t / "docs", t / "estado"
        maestro = [["empleado", "ingreso", "retiro", "salario", "jornada"], ["E1", "2024-01-10", "", "1700000", "42"],
                   ["E2", "2023-05-01", "", "3000000", "42"], ["E3", "2022-01-01", "2026-11-15", "2500000", "42"], ["E4", "2025-02-01", "", "2000000", "42"]]
        _csv(dn / "80-nomina" / "maestro.csv", maestro)
        _csv(dn / "80-nomina" / "nomina-2026-11.csv", [["empleado", "concepto", "cantidad", "valor", "fecha_pago"],
             ["E1", "basico", "30", "1750905", ""], ["E1", "auxilio_transporte", "30", "249095", ""],
             ["E1", "salud_empleado", "", "70036.2", ""], ["E1", "pension_empleado", "", "70036.2", ""], ["E1", "salud_empleador", "", "148826.93", ""],
             ["E1", "pension_empleador", "", "210108.6", ""], ["E2", "basico", "30", "3000000", ""], ["E2", "extra_diurna", "10", "150000", ""],
             ["E2", "salud_empleado", "", "126000", ""], ["E2", "pension_empleado", "", "120000", ""], ["E2", "salud_empleador", "", "267750", ""],
             ["E2", "pension_empleador", "", "378000", ""], ["E4", "basico", "30", "2000000", ""], ["E4", "salud_empleado", "", "80000", ""],
             ["E4", "pension_empleado", "", "80000", ""], ["E4", "salud_empleador", "", "170000", ""], ["E4", "pension_empleador", "", "240000", ""],
             ["E4", "bono", "", "50000", ""], ["E4", "bono", "", "50000", ""],
             ["E1", "caja_empleador", "", "70036.2", ""], ["E2", "caja_empleador", "", "126000", ""], ["E4", "caja_empleador", "", "80000", ""]])
        _csv(dn / "80-nomina" / "novedades.csv", [["empleado", "fecha", "tipo", "horas"], ["E2", "2026-11-03", "extra_diurna", "3"], ["E2", "2026-11-04", "extra_diurna", "2"]])
        _csv(dn / "90-aportes" / "pila.csv", [["empleado", "dias", "ibc"], ["E1", "30", "1750905"], ["E2", "30", "3000000"], ["E5", "30", "1750905"]])
        _csv(dn / "80-nomina" / "provisiones.csv", [["empleado", "concepto", "saldo"], ["E1", "prima", "100000"], ["E2", "prima", "1353790"], ["E4", "prima", "937123"]])
        cfg = {"entity": {"id": "1", "name": "Prueba", "country": "CO"}, "period": "2026-11", "_docs": dn, "_estado": en,
               "payroll": {"concepts": {"bono": "no_salarial"}, "exonerated": True}}
        r = mercedes(cfg, "2026-11", dt.date(2026, 12, 1))
        ok("Mercedes · Colombia: mínimo, aporte, base, afiliación, planilla, tope y recargo de horas extra, provisión y pago doble",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("benefit_underprovisioned", "provision:e1:prima"), ("contribution_base_wrong", "base:e2"), ("contribution_miscalculated", "aporte:e2:pension_empleado"),
            ("duplicate_payment", "doble:e4:bono"), ("employee_not_affiliated", "afiliacion:e4"), ("filing_mismatch", "planilla:e5"),
            ("overtime_over_limit", "tope:e2:2026-45"), ("overtime_rate_wrong", "recargo:e2:extra_diurna"), ("salary_below_minimum", "minimo:e1")])
        ok("Mercedes · lo que está por verificar en su fuente no se calcula, y lo dice",
           any("cesantias" in x["motivo"] for x in r["no_procesado"]) and not any("caja_empleador" in x["motivo"] for x in r["no_procesado"]), True)
        ruta_n = dn / "80-nomina" / "nomina-2026-11.csv"
        original = ruta_n.read_text(encoding="utf-8")
        ruta_n.write_text(original + "E1;sena_empleador;;35018.1;\r\n", encoding="utf-8")
        r2 = mercedes({**cfg, "payroll": {"concepts": {"bono": "no_salarial"}, "exonerated": False}}, "2026-11", dt.date(2026, 12, 1))
        ok("Mercedes · sin exoneración, el SENA se exige sobre la nómina de salarios; el ICBF, que la nómina no trae, no se compara y se dice",
           (sorted(a["key"] for a in r2["alertas"] if a["signal"] == "contribution_miscalculated" and a["key"].endswith(("sena_empleador", "icbf_empleador"))),
            any("icbf_empleador" in x["motivo"] for x in r2["no_procesado"])),
           (["aporte:e2:sena_empleador", "aporte:e4:sena_empleador"], True))
        ruta_n.write_text(original, encoding="utf-8")
        r3 = mercedes({**cfg, "payroll": {"concepts": {"bono": "no_salarial"}}}, "2026-11", dt.date(2026, 12, 1))
        ok("Mercedes · sin saber si está exonerada, no compara salud del empleador, SENA ni ICBF, y lo dice",
           (any(a["key"].endswith(("salud_empleador", "sena_empleador", "icbf_empleador")) for a in r3["alertas"]),
            any("payroll.exonerated" in x["motivo"] for x in r3["no_procesado"])), (False, True))
        (dn / "80-nomina" / "nomina-2026-11.csv").unlink()
        _csv(dn / "80-nomina" / "nomina-2026-12.csv", [["empleado", "concepto", "cantidad", "valor", "fecha_pago"],
             ["E1", "basico", "30", "1750905", "2026-12-30"], ["E1", "prima", "", "1000000", "2026-12-15"], ["E2", "basico", "30", "3000000", "2026-12-30"],
             ["E2", "prima", "", "1575000", "2026-12-22"], ["E3", "basico", "30", "2500000", "2026-12-30"]])
        r = mercedes({**cfg, "period": "2026-12"}, "2026-12", dt.date(2026, 12, 28))
        ok("Mercedes · la prima pagada tarde o sin pagar, y el pago a quien ya se retiró",
           sorted((a["signal"], a["key"]) for a in r["alertas"] if a["signal"] in ("benefit_paid_late", "paid_after_termination")),
           [("benefit_paid_late", "pago:e2:prima:2026-12-20"), ("benefit_paid_late", "pago:e4:prima:2026-12-20"), ("paid_after_termination", "retirado:e3")])
        r = mercedes({**cfg, "entity": {"id": "1", "name": "Prueba", "country": "BR"}}, "2026-12", dt.date(2026, 12, 28))
        ok("Mercedes · un país sin reglas de nómina no se calcula y lo dice", (r["alertas"], bool(r["no_procesado"])), ([], True))
    print(f"\n{'todo en orden' if not fallas else str(len(fallas)) + ' fallas'}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
