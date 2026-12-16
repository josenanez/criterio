#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-security/scripts/seguridad.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-security/scripts/seguridad.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# -*- coding: utf-8 -*-
"""El motor de la familia CISO: lo que calcula el código para Alexis, Guillermo y Amparo.

    python3 seguridad.py <acción> [opciones]       python3 seguridad.py --help

Alexis (criterio-security) procesa el gobierno y los controles: la declaración de aplicabilidad
contra la evidencia de cada control, las revisiones de acceso, las evaluaciones de terceros y las
aceptaciones de riesgo. Guillermo (criterio-vulnerability), las vulnerabilidades: cada hallazgo
del escáner contra el plazo de su severidad, el catálogo KEV, las excepciones, los cierres y la
cobertura de los escaneos. Amparo (criterio-resilience), la respuesta y la recuperación: cada
incidente contra los plazos de la política y la matriz de notificaciones, su revisión posterior y
las pruebas de continuidad y de restauración. Los tres comparten este motor, que vive en
criterio-security y se copia a los otros dos con scripts/sincronizar.py, y el núcleo común de las
familias (`nucleo.py`).

**El modelo de lenguaje (LLM) extrae; este archivo calcula.** Las tablas —la declaración de
aplicabilidad, la tabla de sistemas, el registro de terceros, el de riesgos, el inventario de
activos, las exportaciones del escáner, el catálogo KEV, el seguimiento de la remediación, las
excepciones, la matriz de notificaciones y el calendario de continuidad— las procesa el código. Lo
que solo trae un documento escrito —la evidencia de un control, la revisión de accesos de un
sistema, la evaluación de un tercero, la línea de tiempo de un incidente con sus notificaciones,
su revisión posterior, cada prueba de continuidad— lo extrae el agente a su ficha, con la cita, y
el código lo cruza.

**Los plazos los fija la organización** (ADR 0023): el plazo de corrección de cada severidad, el de
contención de cada incidente, el de su revisión posterior, el de cada notificación y la frecuencia
de cada revisión y de cada prueba salen de su política, de su matriz y de sus registros. Lo único
que viene de una fuente externa es la fecha de corrección del catálogo KEV (F-06), que el catálogo
trae, y la escala de severidad del CVSS (F-05) cuando el escáner da el puntaje y no la severidad.

**Lo que nunca procesa:** credenciales, llaves ni respaldos. `EXCLUIDOS` los deja fuera por
omisión y cada reporte dice qué excluyó. Nada aquí se conecta a un sistema, corre un escaneo, acepta
un riesgo o califica la madurez de la organización.

Librería estándar, sin dependencias.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import nucleo as N  # noqa: E402
from nucleo import tx, tv  # noqa: E402,F401
from nucleo import (  # noqa: E402
    _csv, _hoy, _m, _xlsx, alerta, escribir_json, fecha, filas_de, iso, leer_json, marco_reporte,
    norm, numero, ordenar, registro_corridas, rel,
)

ESTRUCTURA = AQUI / "estructura.json"
SUB = {"alexis": "seguridad", "guillermo": "vulnerabilidades", "amparo": "resiliencia"}
FECHA_EN_NOMBRE = re.compile(r"(\d{4})[-_](\d{2})[-_](\d{2})")
VERDAD = ("si", "s", "yes", "y", "x", "true", "1", "verdadero", "aplica", "aplicable")

# ================================================================ lo que nunca se procesa

# Credenciales, llaves y respaldos: el motor no los abre ni los convierte, y el reporte dice cuáles
# dejó fuera. La configuración puede agregar extensiones (`exclude.extensions`), nunca quitar estas.
EXCLUIDOS = {
    "extensiones": {".pem", ".key", ".pfx", ".p12", ".jks", ".keystore", ".kdbx", ".ppk", ".ovpn", ".asc", ".gpg",
                    ".bak", ".dump", ".sql", ".tar", ".tgz", ".gz", ".zip", ".7z", ".rar", ".vhd", ".vhdx", ".vmdk", ".iso", ".img"},
    "nombres": re.compile(r"^(id_(rsa|dsa|ecdsa|ed25519)|\.env|credencial|password|contrasena|secret|token|llave_privada|private_key)", re.I),
}


def excluidos(docs: Path, cfg: dict) -> list[dict]:
    """Los archivos que el motor deja fuera por ser credenciales, llaves o respaldos."""
    ext = EXCLUIDOS["extensiones"] | {("." + e.lstrip(".")).lower() for e in ((cfg.get("exclude") or {}).get("extensions") or [])}
    out = []
    for p in sorted(docs.rglob("*")) if docs and docs.is_dir() else []:
        if not p.is_file():
            continue
        motivo = None
        # La exportación por archivos de Defender (F-09) es JSON comprimido: en 50-escaneos/ no es un respaldo.
        if p.name.lower().endswith(".json.gz") and "50-escaneos" in p.relative_to(docs).parts:
            continue
        if p.suffix.lower() in ext:
            motivo = tx('excluido por omisión: {0} es una llave, una credencial o un respaldo', p.suffix.lower())
        elif EXCLUIDOS["nombres"].match(norm(p.stem) if not p.name.startswith(".") else p.name):
            motivo = tx('excluido por omisión: por su nombre es una credencial o una llave')
        if motivo:
            out.append({"archivo": rel(p, docs), "motivo": motivo})
    return out


def _excluido(p: Path, lista: list[dict], docs: Path) -> bool:
    return rel(p, docs) in {x["archivo"] for x in lista}


# ================================================================ las tablas

class Hoja:
    """Una tabla con sus columnas canónicas, por su cabecera o por el mapeo de la configuración, y
    la fila de origen de cada dato para citarla."""

    def __init__(self, ruta: Path, requeridas: list[str], opcionales: list[str], alias: dict, columnas: dict | None = None,
                 filas: list | None = None):
        self.ruta, self.faltan, self.filas, self.mapa = ruta, [], [], {}
        filas = filas_de(ruta) if filas is None else filas
        fijas = {k: norm(v) for k, v in (columnas or {}).items() if v}
        cand = {c: ([fijas[c]] if c in fijas else alias.get(c, [c])) for c in list(requeridas) + list(opcionales)}
        inicio = 0
        for i, f in enumerate(filas[:15]):
            nf = {norm(x) for x in f}
            if any(set(cand[c]) & nf for c in requeridas):
                inicio = i
                break
        if not filas:
            self.faltan = list(requeridas)
            return
        cab = [norm(x) for x in filas[inicio]]
        for campo, cs in cand.items():
            for c in cs:
                if c in cab and cab.index(c) not in self.mapa.values():
                    self.mapa[campo] = cab.index(c)
                    break
        self.faltan = [c for c in requeridas if c not in self.mapa]
        self.cabecera = filas[inicio]
        for k, f in enumerate(filas[inicio + 1:], start=inicio + 2):
            if not any(str(x).strip() for x in f):
                continue
            fila = {"_fila": k}
            for campo, i in self.mapa.items():
                v = f[i] if i < len(f) else ""
                fila[campo] = v.strip() if isinstance(v, str) else v
            self.filas.append(fila)

    def cita(self, fila: dict, base: Path) -> dict:
        return {"archivo": rel(self.ruta, base), "fila": fila.get("_fila")}


def hallar(carpeta: Path, *patrones: str) -> list[Path]:
    """Las tablas de una carpeta cuyo nombre empieza por alguno de los patrones."""
    if not carpeta.is_dir():
        return []
    pats = [norm(x) for x in patrones]
    # «4.4_sistemas_y_terceros_2026-09-30»: el número del ítem del requerimiento no es parte del nombre.
    return sorted(p for p in carpeta.iterdir() if p.is_file() and not p.name.startswith(".")
                  and p.suffix.lower() in (".csv", ".xlsx") and any(re.sub(r"^[\d_]+", "", norm(p.stem)).startswith(x) for x in pats))


def leer_tabla(docs: Path, carpeta: str, patrones: tuple, requeridas: list, opcionales: list, alias: dict,
               columnas: dict | None, no_proc: list, que: str) -> Hoja | None:
    rutas = hallar(docs / carpeta, *patrones)
    if not rutas:
        no_proc.append({"archivo": f"{carpeta}/", "motivo": tx('no está {0}', que)})
        return None
    t = Hoja(rutas[-1], requeridas, opcionales, alias, columnas)
    if t.faltan:
        no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return None
    return t


def si(v) -> bool:
    return norm(v) in VERDAD


def control_id(v) -> str:
    """«A.8.13», «8.13» y «A 8.13 Respaldo» son el mismo control."""
    m = re.search(r"(\d+)\s*[.]\s*(\d+)", str(v or ""))
    return f"{int(m[1])}.{int(m[2])}" if m else norm(v)


PERIODOS = {"diaria": 1, "diario": 1, "semanal": 7, "quincenal": 15, "mensual": 31, "bimestral": 62, "trimestral": 92,
            "cuatrimestral": 123, "semestral": 183, "anual": 366, "daily": 1, "weekly": 7, "monthly": 31,
            "quarterly": 92, "semiannual": 183, "annual": 366, "yearly": 366}


def dias_de(v) -> int | None:
    """Una periodicidad en días: «trimestral», «90», «cada 90 días»."""
    n = norm(v)
    if not n:
        return None
    if n in PERIODOS:
        return PERIODOS[n]
    x = numero(re.sub(r"[^\d.,]", "", str(v)))
    return int(x) if x else None


# ================================================================ las severidades

SEVERIDADES = ("critica", "alta", "media", "baja")
SEV_SINONIMOS = {"critica": "critica", "critical": "critica", "critico": "critica", "urgente": "critica", "urgent": "critica",
                 "alta": "alta", "high": "alta", "alto": "alta", "importante": "alta", "severe": "alta",
                 "media": "media", "medium": "media", "moderada": "media", "moderate": "media", "medio": "media",
                 "baja": "baja", "low": "baja", "bajo": "baja",
                 "ninguna": "ninguna", "none": "ninguna", "info": "ninguna", "informational": "ninguna",
                 "informativa": "ninguna", "informativo": "ninguna", "log": "ninguna"}


def severidad_cvss(puntaje: float | None) -> str | None:
    """La escala cualitativa del CVSS (F-05, tabla 22): 0.0 ninguna; 0.1–3.9 baja; 4.0–6.9 media;
    7.0–8.9 alta; 9.0–10.0 crítica."""
    if puntaje is None:
        return None
    if puntaje <= 0:
        return "ninguna"
    if puntaje < 4.0:
        return "baja"
    if puntaje < 7.0:
        return "media"
    if puntaje < 9.0:
        return "alta"
    return "critica"


def severidad(texto, puntaje=None) -> str | None:
    """La severidad que dice el escáner o la política; si no la dice, la de su puntaje CVSS."""
    s = SEV_SINONIMOS.get(norm(texto))
    if s:
        return s
    m = re.match(r"^(\d)", norm(texto))
    if m and not puntaje:                                    # «4 - High», niveles numéricos de algunos escáneres
        return None
    return severidad_cvss(numero(puntaje)) if puntaje not in (None, "") else None


# ================================================================ las fechas con hora

def fecha_hora(v) -> dt.datetime | None:
    """«2026-09-14T10:30», «2026-09-14 10:30», «14/09/2026 10:30» o solo la fecha, a medianoche."""
    if v in (None, ""):
        return None
    if isinstance(v, dt.datetime):
        return v
    s = str(v).strip()
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{1,2}):(\d{2}))?", s) or None
    if m:
        try:
            return dt.datetime(int(m[1]), int(m[2]), int(m[3]), int(m[4] or 0), int(m[5] or 0))
        except ValueError:
            return None
    m = re.match(r"^(\d{1,2})/(\d{1,2})/(\d{4})(?:[T ](\d{1,2}):(\d{2}))?", s)
    if m:
        try:
            return dt.datetime(int(m[3]), int(m[2]), int(m[1]), int(m[4] or 0), int(m[5] or 0))
        except ValueError:
            return None
    d = fecha(s)
    return dt.datetime(d.year, d.month, d.day) if d else None


def horas(a: dt.datetime, b: dt.datetime) -> float:
    return round((b - a).total_seconds() / 3600, 1)


def fin_del_dia(d: dt.date) -> dt.datetime:
    return dt.datetime(d.year, d.month, d.day, 23, 59)


# ================================================================ el escáner y el catálogo KEV

# El catálogo KEV, como lo publica CISA (F-06): cada campo que el lector procesa, con su nombre en el
# archivo. La clave es el campo en families/criterio-ciso/fuentes.json; la puerta de las familias
# falla si el motor usa uno que no está verificado.
CAMPOS_KEV = {
    "cveID": "cve",
    "vendorProject": "fabricante",
    "product": "producto",
    "vulnerabilityName": "nombre",
    "dateAdded": "agregada",
    "dueDate": "vence",
    "knownRansomwareCampaignUse": "ransomware",
}

# La exportación de un escáner: ninguna marca entra en la 0.1.0 (ADR 0023). Las cabeceras de uso
# común, y el mapeo del setup (`scanner.columns`) para lo que no coincida.
ALIAS_ESCANER = {
    "activo": ["activo", "host", "hostname", "asset", "asset_name", "devicename", "ip", "ip_address", "direccion_ip", "dns_name", "netbios_name", "equipo", "asset_ip_address", "asset_hostname",
               "activo_id", "asset_id"],
    "vulnerabilidad": ["cve", "cves", "cve_id", "cveid", "definition_cve", "vulnerabilidad", "vulnerability_id", "plugin_id", "definition_id", "plugin", "qid", "id_vulnerabilidad", "vulnerability_cve_ids"],
    "titulo": ["titulo", "title", "name", "plugin_name", "definition_name", "vulnerability", "nombre", "vulnerability_title", "titulo_vulnerabilidad"],
    "severidad": ["severidad", "severidad_escaner", "severidad_fabricante", "severity", "vulnerabilityseveritylevel", "risk", "riesgo", "risk_factor", "vulnerability_severity_level"],
    "cvss": ["cvss", "cvss_score", "cvssscore", "cvss_base_score", "cvss_v4", "cvss_v4_0_base_score", "definition_cvss4_base_score",
             "cvss_v3_base_score", "definition_cvss3_base_score", "cvss_v3", "puntaje_cvss", "vulnerability_cvss_score", "cvss_base", "cvss3_base", "vulnerability_cvssv3_score"],
    "primera": ["primera_deteccion", "fecha_primera_deteccion", "first_found", "first_seen", "first_observed", "firstseentimestamp", "first_detected", "first_discovered", "date_first_discovered", "detectada"],
    "fecha": ["fecha_escaneo", "scan_date", "fecha", "last_seen", "lastseentimestamp", "last_found", "last_detected", "date_most_recently_discovered"],
    "estado": ["estado", "state", "status", "vulnerability_status", "vuln_status"],
    # El identificador del fabricante, para el hallazgo sin CVE: Plugin ID en Tenable (F-08), QID en Qualys.
    "plugin": ["plugin_id", "definition_id", "plugin", "qid"],
    # El código del activo en el inventario, cuando la exportación lo trae además de su IP o su nombre: con él
    # se reconoce el activo en el seguimiento y en las excepciones, que lo nombran por su código (CISO-18).
    "id_activo": ["asset_id", "id_activo", "activo_id", "id_del_activo", "codigo_activo"],
}
LISTA_ESCANEADOS = ("activos_escaneados", "scanned_assets", "assets_scanned", "lista_de_activos")
ALIAS_LISTA_ESCANEADOS = {"activo": ["activo_id", "activo", "asset_id", "id_activo", "hostname", "host", "asset", "asset_name"],
                          "ip": ["ip", "ip_address", "direccion_ip", "asset_ip_address"], "fecha": ["fecha_escaneo", "scan_date", "fecha", "last_scanned"]}
# Los formatos de los fabricantes, cada uno con su fuente y con las columnas que lo identifican.
# Tenable: la exportación CSV de hallazgos de Tenable Vulnerability Management (F-08): un hallazgo en
# estado «fixed» ya no se detecta, y no cuenta como abierto. Microsoft Defender: la exportación de
# vulnerabilidades de software por dispositivo (F-09), en JSON —por respuesta o por archivos .json.gz—,
# que lista las vulnerabilidades encontradas y no todos los equipos: no dice qué equipo se escaneó.
CAMPOS_TENABLE = {
    "TVM-ASSET": "asset.name · Asset Name",
    "TVM-IPV4": "asset.display_ipv4_address · IPv4 Address",
    "TVM-PLUGIN": "definition.id · Plugin ID",
    "TVM-NOMBRE": "definition.name · Plugin Name",
    "TVM-CVE": "definition.cve · CVE",
    "TVM-SEVERIDAD": "severity · Severity, la severidad basada en el CVSS",
    "TVM-CVSS3": "definition.cvss3.base_score · CVSSv3 Base Score",
    "TVM-CVSS4": "definition.cvss4.base_score · CVSSv4 Base Score",
    "TVM-PRIMERA": "first_observed · First Seen, la fecha en que un escaneo la encontró por primera vez en el activo",
    "TVM-ULTIMA": "last_seen · Last Seen",
    "TVM-ESTADO": "state · State: New, Active, Resurfaced o Fixed —detectada antes y ya no—",
}
CAMPOS_DEFENDER = {
    "MDVM-DEVICE": "DeviceName · el nombre del dispositivo (con DeviceId)",
    "MDVM-CVE": "CveId",
    "MDVM-SEVERIDAD": "VulnerabilitySeverityLevel",
    "MDVM-CVSS": "CvssScore",
    "MDVM-PRIMERA": "FirstSeenTimestamp",
    "MDVM-ULTIMA": "LastSeenTimestamp",
    "MDVM-SOFTWARE": "SoftwareName, SoftwareVendor y SoftwareVersion",
    "MDVM-ARCHIVOS": "la exportación por archivos: JSON multilínea comprimido con GZIP (.json.gz)",
}
FORMATOS_ESCANER = [
    ("Tenable Vulnerability Management", "F-08", {"asset_name", "definition_id"}, True),
    ("Microsoft Defender Vulnerability Management", "F-09", {"devicename", "cveid"}, False),
]
FIJADO = {"fixed", "corregida", "corregido", "remediada", "remediado", "remediated"}


def filas_json(ruta: Path) -> list[list]:
    """Una exportación en JSON como tabla: un objeto por línea (la de archivos de Defender, .json.gz) o
    una respuesta con su lista en «value». La cabecera son las llaves, en el orden en que aparecen."""
    import gzip
    abrir = gzip.open if ruta.suffix.lower() == ".gz" else open
    with abrir(ruta, "rt", encoding="utf-8") as fh:
        texto = fh.read()
    try:
        d = json.loads(texto)
        objetos = (d["value"] if "value" in d else [d]) if isinstance(d, dict) else d
    except json.JSONDecodeError:
        objetos = [json.loads(x) for x in texto.splitlines() if x.strip()]
    cab: list[str] = []
    for o in objetos:
        cab += [k for k in o if k not in cab]
    return [cab] + [["" if o.get(k) is None else str(o.get(k)) for k in cab] for o in objetos if isinstance(o, dict)]


def formato_escaner(cabecera: list) -> tuple[str | None, str | None, bool]:
    """El fabricante de una exportación, por sus columnas: su nombre, su fuente y si dice qué equipos se escanearon."""
    cab = {norm(x) for x in cabecera}
    for nombre, fuente, firma, cubre in FORMATOS_ESCANER:
        if firma <= cab:
            return nombre, fuente, cubre
    return None, None, True
CVE = re.compile(r"CVE-\d{4}-\d{4,}", re.I)


def cves(v) -> list[str]:
    return sorted({x.upper() for x in CVE.findall(str(v or ""))})


def vuln_id(v) -> str:
    c = cves(v)
    return c[0] if c else str(v or "").strip()


def es_kev(p: Path) -> bool:
    n = norm(p.stem)
    return n.startswith("known_exploited") or n.startswith("kev") or n.startswith("catalogo_kev")


def catalogo_kev(docs: Path, no_proc: list) -> tuple[dict, str | None]:
    rutas = [p for p in (docs / "50-escaneos").iterdir() if p.is_file() and p.suffix.lower() in (".csv", ".xlsx") and es_kev(p)] \
        if (docs / "50-escaneos").is_dir() else []
    if not rutas:
        no_proc.append({"archivo": "50-escaneos/", "motivo": tx('no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado')})
        return {}, None
    ruta = sorted(rutas)[-1]
    t = Hoja(ruta, ["cveID", "dueDate"], [k for k in CAMPOS_KEV if k not in ("cveID", "dueDate")],
             {k: [norm(k)] for k in CAMPOS_KEV})
    if t.faltan:
        no_proc.append({"archivo": rel(ruta, docs), "motivo": tx('el catálogo no trae {0} (F-06)', ', '.join(t.faltan))})
        return {}, rel(ruta, docs)
    out = {}
    for f in t.filas:
        c = str(f["cveID"]).strip().upper()
        if CVE.fullmatch(c):
            out[c] = {CAMPOS_KEV[k]: f.get(k) for k in CAMPOS_KEV} | {"vence": fecha(f.get("dueDate")), "agregada": fecha(f.get("dateAdded")),
                                                                      "cita": t.cita(f, docs)}
    return out, rel(ruta, docs)


def escaneos(docs: Path, cfg: dict, no_proc: list, excl: list) -> list[dict]:
    """Cada exportación del escáner con su fecha —la del nombre, o la más reciente de sus filas— y
    sus filas: un activo que aparece en una fila, aunque sea informativa, fue escaneado."""
    out, listas = [], []
    carpeta = docs / "50-escaneos"
    cols = (cfg.get("scanner") or {}).get("columns") or {}
    for p in sorted(carpeta.iterdir()) if carpeta.is_dir() else []:
        if not p.is_file() or p.name.startswith(".") or es_kev(p) or _excluido(p, excl, docs):
            continue
        # La lista de los activos que el escaneo cubrió, aparte de sus hallazgos (requerimiento 4.12): dice qué
        # activo se escaneó aunque no tenga ninguna vulnerabilidad.
        if any(x in norm(p.stem) for x in LISTA_ESCANEADOS):
            t = Hoja(p, ["activo"], ["ip", "fecha"], ALIAS_LISTA_ESCANEADOS, (cfg.get("scanner") or {}).get("scanned_columns"))
            m = FECHA_EN_NOMBRE.search(p.name)
            f = dt.date(int(m[1]), int(m[2]), int(m[3])) if m else max((fecha(x.get("fecha")) for x in t.filas if fecha(x.get("fecha"))), default=None)
            if t.faltan or not f:
                no_proc.append({"archivo": rel(p, docs), "motivo": tx('la lista de activos escaneados no trae ') + (", ".join(t.faltan) if t.faltan else tx('su fecha'))})
                continue
            listas.append({"archivo": rel(p, docs), "fecha": f, "activos": {norm(x["activo"]) for x in t.filas} | {norm(x["ip"]) for x in t.filas if x.get("ip")}})
            continue
        es_json = p.suffix.lower() == ".json" or p.name.lower().endswith(".json.gz")
        if p.suffix.lower() not in (".csv", ".xlsx") and not es_json:
            no_proc.append({"archivo": rel(p, docs), "motivo": tx('una exportación del escáner se procesa en CSV, Excel o, la de Defender, en JSON')})
            continue
        try:
            crudas = filas_json(p) if es_json else None
        except (OSError, ValueError) as err:
            no_proc.append({"archivo": rel(p, docs), "motivo": tx('el JSON no se pudo leer: {0}', err)})
            continue
        t = Hoja(p, ["activo", "vulnerabilidad"], ["titulo", "severidad", "cvss", "primera", "fecha", "estado", "plugin", "id_activo"], ALIAS_ESCANER, cols, crudas)
        if t.faltan:
            no_proc.append({"archivo": rel(p, docs), "motivo": tx('faltan las columnas {0}: dilas en scanner.columns', ', '.join(t.faltan))})
            continue
        m = FECHA_EN_NOMBRE.search(p.name)
        f = dt.date(int(m[1]), int(m[2]), int(m[3])) if m else max((fecha(x.get("fecha")) for x in t.filas if fecha(x.get("fecha"))), default=None)
        if not f:
            no_proc.append({"archivo": rel(p, docs), "motivo": tx('sin la fecha del escaneo, en el nombre del archivo o en una columna')})
            continue
        filas, activos, ids = [], set(), {}
        sin_sev = 0
        for x in t.filas:
            activos.add(norm(x["activo"]))
            if x.get("id_activo") not in (None, ""):
                ids[norm(x["id_activo"])] = norm(x["activo"])
                # El inventario nombra el activo por su código: la fila prueba que ese código se escaneó.
                activos.add(norm(x["id_activo"]))
            # Un hallazgo que el escáner ya no detecta (Tenable, «fixed», F-08) prueba que el activo se
            # escaneó, y no está abierto.
            if norm(x.get("estado")) in FIJADO:
                continue
            s = severidad(x.get("severidad"), x.get("cvss"))
            if s is None:
                sin_sev += 1
            filas.append({"activo": str(x["activo"]).strip(), "a": norm(x["activo"]), "vuln": vuln_id(x["vulnerabilidad"]) or str(x.get("plugin") or "").strip(),
                          "cves": cves(x["vulnerabilidad"]) or cves(x.get("titulo")), "titulo": x.get("titulo") or "",
                          "sev": s, "primera": fecha(x.get("primera")), "cita": t.cita(x, docs)})
        if sin_sev:
            no_proc.append({"archivo": rel(p, docs), "motivo": tx('{0} filas sin severidad ni puntaje CVSS: no se les aplica un plazo', sin_sev)})
        nombre, fuente, cubre = formato_escaner(t.cabecera)
        out.append({"archivo": rel(p, docs), "fecha": f, "filas": filas, "activos": activos, "ids": ids, "formato": nombre, "fuente": fuente, "cubre": cubre})
    # Con la lista, el escaneo de esa fecha cubre todos sus activos: el que está en la lista y no tiene hallazgos
    # se escaneó y salió limpio. Sin exportación de hallazgos de esa fecha, la lista es un escaneo sin hallazgos.
    # La lista nombra el activo por su código; la exportación, a veces, por su nombre: se traduce con el código que la exportación trae.
    nombres = {k: v for e in out for k, v in (e.get("ids") or {}).items()}
    for l in listas:
        l["activos"] |= {nombres[a] for a in l["activos"] if a in nombres}
        e = next((e for e in out if e["fecha"] == l["fecha"]), None)
        if e:
            e["activos"] |= l["activos"]
            e["cubre"] = True
            e["lista"] = l["archivo"]
        else:
            out.append({"archivo": l["archivo"], "fecha": l["fecha"], "filas": [], "activos": l["activos"], "ids": {}, "formato": tx('lista de activos escaneados'),
                        "fuente": None, "cubre": True, "lista": l["archivo"]})
    return sorted(out, key=lambda e: (e["fecha"], e["archivo"]))


# ================================================================ la configuración

DEFECTOS = {
    "thresholds": {"scan_window_days": 30},
    "vulnerability": {"sla_days": {}, "publish": False},
    "incident": {"containment_hours": {}, "review_days": None},
    "report": {"language": "es"},
}
SEVERIDAD = {
    "asset_end_of_life": 1, "kev_mitigated_without_evidence": 1, "asset_not_in_inventory": 2,
    "intrusion_dwell_over_threshold": 2, "exfiltration_scope_undetermined": 1, "extortion_deadline_without_decision": 1, "containment_without_continuity_plan": 2,
    "kev_past_due": 1, "incident_notification_late": 1, "control_without_evidence": 1, "vuln_past_sla": 1,
    "incident_response_late": 2, "risk_acceptance_expired": 2, "vuln_exception_expired": 2, "restore_test_overdue": 2,
    "vuln_closed_without_rescan": 2, "access_review_overdue": 2, "access_change_not_executed": 1, "third_party_assessment_overdue": 2,
    "continuity_test_overdue": 2, "control_evidence_stale": 3, "soa_control_unassigned": 3, "asset_not_scanned": 3,
    "incident_without_review": 3,
    "backup_gap_over_rpo": 1, "pentest_finding_past_sla": 1, "pentest_closed_without_retest": 2,
    "exception_expired": 1, "exception_without_approval": 2, "exception_without_owner": 3,
    "guest_account_inactive": 2, "guest_account_unowned": 2, "payment_sod_conflict": 1, "vendor_remote_access_uncontrolled": 1, "ai_agent_without_controls": 2,
}
N.SEVERIDAD.update(SEVERIDAD)


def umbral(cfg: dict, k: str):
    return (cfg.get("thresholds") or {}).get(k, DEFECTOS["thresholds"][k])


def plazos(cfg: dict, seccion: str, clave: str) -> dict:
    """Los plazos por severidad de la política, con la severidad canónica."""
    out = {}
    for k, v in ((cfg.get(seccion) or {}).get(clave) or {}).items():
        s = SEV_SINONIMOS.get(norm(k))
        if s in SEVERIDADES and numero(v) is not None:
            out[s] = numero(v)
    return out


def revisar_config(cfg: dict, rol: str) -> list[str]:
    p = []
    ent = cfg.get("entity") or {}
    for k in ("id", "name", "country"):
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
    if rol == "guillermo":
        sla = plazos(cfg, "vulnerability", "sla_days")
        faltan = [s for s in SEVERIDADES if s not in sla]
        if faltan:
            p.append(tx('vulnerability.sla_days: faltan los plazos de {0}, en días, como los dice la política de gestión de vulnerabilidades', ', '.join(faltan)))
    if rol == "amparo":
        cont = plazos(cfg, "incident", "containment_hours")
        faltan = [s for s in SEVERIDADES if s not in cont]
        if faltan:
            p.append(tx('incident.containment_hours: faltan los plazos de contención de {0}, en horas, como los dice la política de respuesta a incidentes', ', '.join(faltan)))
        _rd = (cfg.get("incident") or {}).get("review_days")
        if (numero(_rd) is None and not isinstance(_rd, dict)) or (isinstance(_rd, dict) and not plazos(cfg, "incident", "review_days")):
            p.append(tx('incident.review_days vacío: los días que da la política para la revisión posterior de un incidente cerrado, uno para todo o uno por severidad ({{"critica": 5, "alta": 10}}); incident.review_business_days en true si son hábiles'))
    return p


def _ficha(cfg: dict, rol: str, periodo: str) -> dict:
    return leer_json(cfg["_estado"] / SUB[rol] / periodo / "ficha.json", {}) or {}


def _campo(d: dict, *claves):
    for k in claves:
        if d.get(k) not in (None, ""):
            return d[k]
    return None


def _sin_ficha(docs: Path, carpeta: str, citadas: set, excl: list, aviso: str) -> list[str]:
    """Los documentos de una carpeta que la ficha no cita: se le dice a quien la escribe."""
    out = []
    citadas = {str(s).split(",")[0].strip() for s in citadas}       # «10-controles/x.pdf, p. 2» cita el archivo
    base = docs / carpeta
    for p in sorted(x for x in base.rglob("*") if x.is_file() and not x.name.startswith(".")) if base.is_dir() else []:
        if p.suffix.lower() in (".csv", ".xlsx") or _excluido(p, excl, docs):
            continue
        r = rel(p, docs)
        if r not in citadas:
            out.append(tx('{0} no está en la ficha: {1}', r, aviso))
    return out


# ================================================================ Alexis · el gobierno y los controles

ALIAS_SOA = {"control": ["control", "id_control", "numero", "control_id", "codigo"], "nombre": ["nombre", "nombre_control", "control_name", "titulo"],
             "aplicable": ["aplicable", "aplica", "applicable", "incluido"], "estado": ["estado", "implementacion", "estado_implementacion", "status"],
             "responsable": ["responsable", "dueno", "owner", "propietario"], "periodicidad": ["periodicidad", "frecuencia", "frequency", "cada"],
             "justificacion": ["justificacion", "justification"]}
# Una sola tabla de sistemas y terceros, con una columna que dice de qué es cada fila (CISO-17): cada uno
# toma sus filas por esa columna, y la frecuencia de la revisión o de la evaluación por su nombre común.
FRECUENCIA_COMUN = ["frecuencia_revision_evaluacion", "frecuencia_revision_o_evaluacion", "frecuencia", "periodicidad"]
ALIAS_SISTEMAS = {"sistema": ["sistema", "sistema_id", "system", "system_id", "aplicacion", "codigo", "id_sistema", "id_registro"],
                  "revision_dias": ["revision_dias", "revision_accesos_dias", "frecuencia_revision_dias", "cada_dias", "revision_de_accesos",
                                    "frecuencia_revision", "frecuencia_revision_accesos"] + FRECUENCIA_COMUN,
                  "criticidad": ["criticidad", "criticality"], "responsable": ["responsable", "owner", "dueno"], "tipo": ["tipo", "tipo_entidad", "type", "clase"]}
ALIAS_TERCEROS = {"tercero": ["tercero", "tercero_id", "proveedor", "proveedor_id", "third_party", "vendor", "vendor_id", "codigo", "id_tercero", "id_registro"], "critico": ["critico", "critical", "es_critico"],
                  # La plantilla de la fase 3 trae una sola columna de frecuencia para sistemas y terceros.
                  "evaluacion_dias": ["evaluacion_dias", "frecuencia_evaluacion_dias", "cada_dias", "reevaluacion_dias", "frecuencia_evaluacion"] + FRECUENCIA_COMUN
                                     + ["frecuencia_revision_accesos"],
                  "criticidad": ["criticidad", "criticality", "nivel"], "servicio": ["servicio", "service"], "tipo": ["tipo", "tipo_entidad", "type", "clase"]}
ES_SISTEMA = ("sistema", "system", "aplicacion", "application")
# La revisión de accesos en tabla: la cuenta, la decisión y la fecha en que se ejecutó.
ALIAS_REVISION_ACCESOS = {"usuario": ["usuario", "usuario_id", "cuenta", "user", "user_id", "account", "login"],
                          "decision": ["decision", "accion", "resultado", "decision_revision", "action", "outcome"],
                          "sistema": ["sistema", "sistema_id", "system", "aplicacion"],
                          "fecha_ejecucion": ["fecha_ejecucion", "ejecutada_el", "fecha_de_ejecucion", "executed_on", "completed_on", "fecha_cambio"],
                          "fecha_revision": ["fecha_revision", "fecha_de_revision", "review_date", "revisada_el"],
                          "estado": ["estado_cuenta", "estado", "account_status", "status"], "rol": ["rol", "perfil", "role"],
                          "revisor": ["revisor", "reviewer", "revisado_por"]}
CAMBIO_DE_ACCESO = ("revocar", "revoca", "retirar", "eliminar", "dar_de_baja", "baja", "deshabilitar", "bloquear", "modificar", "cambiar", "revoke", "remove",
                    "disable", "modify", "change")
ES_TERCERO = ("tercero", "proveedor", "third", "vendor")
# Con una criticidad por niveles y sin la columna «crítico», cuentan como críticos los dos niveles de arriba:
# la evaluación periódica de un tercero se le exige al crítico y al alto (third_parties.critical_levels lo cambia).
CRITICOS = ("critico", "critica", "critical", "alto", "alta", "high")


def de_tipo(x: dict, prefijos: tuple) -> bool:
    """En una tabla mixta, si la fila es de este tipo; sin la columna, todas lo son."""
    return x.get("tipo") in (None, "") or norm(x["tipo"]).startswith(prefijos)
ALIAS_RIESGOS = {"riesgo": ["riesgo", "id", "id_riesgo", "riesgo_id", "codigo", "risk"], "descripcion": ["descripcion", "description"],
                 "decision": ["decision", "tratamiento", "treatment"], "aceptado_por": ["aceptado_por", "aprobado_por", "accepted_by"],
                 "revision": ["revision", "fecha_revision", "revisar_el", "vence", "vigencia", "vigencia_hasta", "vigente_hasta", "review_date"]}
OPERANDO = ("implementado", "implementada", "operando", "operativo", "operativa", "en_operacion", "implemented", "operating")


def revisar_ficha_alexis(f: dict) -> list[str]:
    p = []
    for k, (lista, campos) in {"evidence": ("evidence", ("control", "date", "source")),
                               "access_reviews": ("access_reviews", ("system", "date", "source")),
                               "third_party_assessments": ("third_party_assessments", ("third_party", "date", "source"))}.items():
        for i, x in enumerate(f.get(lista) or []):
            for c in campos:
                if x.get(c) in (None, ""):
                    p.append(tx('{0}[{1}]: falta {2}', k, i, c))
            if x.get("date") and not fecha(x.get("date")):
                p.append(tx('{0}[{1}]: la fecha «{2}» no es una fecha', k, i, x.get('date')))
    for i, q in enumerate(f.get("questions") or []):
        if not (q.get("question") and q.get("answer")):
            p.append(tx('questions[{0}]: lleva question y answer', i))
    return p


def alexis(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _pais(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "alexis", periodo)
    problemas = revisar_ficha_alexis(ficha)
    excl = excluidos(docs, cfg)
    al: list[dict] = []
    no_proc: list[dict] = list(excl)
    cols = cfg.get("columns") or {}

    # La evidencia de cada control, de la ficha.
    evid: dict[str, list] = {}
    for e in ficha.get("evidence") or []:
        d = fecha(e.get("date"))
        if d and d <= hoy:
            evid.setdefault(control_id(e.get("control")), []).append({"fecha": d, "fuente": e.get("source")})
    citadas = {str(x.get("source")) for k in ("evidence", "access_reviews", "third_party_assessments", "reviewed") for x in ficha.get(k) or []}
    for carpeta, que in (("10-controles", tx('es evidencia de un control; corre security-scan')),
                         ("20-accesos", tx('es una revisión de accesos; corre security-scan')),
                         ("30-terceros", tx('es la evaluación de un tercero; corre security-scan'))):
        problemas += _sin_ficha(docs, carpeta, citadas, excl, que)

    # 1 · La declaración de aplicabilidad.
    controles = []
    soa = leer_tabla(docs, "00-referencia", ("declaracion", "soa", "aplicabilidad"), ["control", "aplicable"],
                     ["nombre", "estado", "responsable", "periodicidad", "justificacion"], ALIAS_SOA, cols.get("soa"), no_proc,
                     tx('la declaración de aplicabilidad'))
    for x in soa.filas if soa else []:
        cid = control_id(x["control"])
        aplica, opera = si(x.get("aplicable")), norm(x.get("estado")) in OPERANDO
        per = dias_de(x.get("periodicidad"))
        ev = sorted(evid.get(cid, []), key=lambda e: e["fecha"])
        ultima = ev[-1] if ev else None
        vence = ultima["fecha"] + dt.timedelta(days=per) if ultima and per else None
        fila = {"control": cid, "nombre": x.get("nombre") or "", "aplicable": aplica, "estado": x.get("estado") or "",
                "responsable": x.get("responsable") or "", "periodicidad_dias": per, "evidencias": len(ev),
                "ultima": iso(ultima["fecha"]) if ultima else None, "vence": iso(vence)}
        controles.append(fila)
        if not aplica:
            continue
        cita = soa.cita(x, docs)
        nombre = f"{x['control']}{' · ' + x['nombre'] if x.get('nombre') else ''}"
        if not (x.get("responsable") or "").strip():
            al.append(alerta("soa_control_unassigned", tx('{0}: aplicable y sin responsable en la declaración', nombre), cita, clave=f"responsable:{cid}"))
        if opera and not ev:
            al.append(alerta("control_without_evidence", tx('{0}: figura «{1}» y la ficha no tiene ninguna evidencia de que operó', nombre, x.get('estado')),
                             cita, responsable=x.get("responsable") or None, clave=f"evidencia:{cid}"))
        elif opera and vence and vence < hoy:
            al.append(alerta("control_evidence_stale", tx('{0}: la evidencia más reciente es del {1} y su periodicidad es de {2} días; venció el {3}', nombre, iso(ultima['fecha']), per, iso(vence)),
                             [cita, {"archivo": ultima["fuente"]}], responsable=x.get("responsable") or None,
                             dias=(hoy - vence).days, clave=f"vigencia:{cid}"))

    # 2 · Las revisiones de acceso.
    revs: dict[str, list] = {}
    for r in ficha.get("access_reviews") or []:
        d = fecha(r.get("date"))
        if d and d <= hoy:
            revs.setdefault(norm(r.get("system")), []).append({"fecha": d, "fuente": r.get("source"), "revisor": r.get("reviewer")})
        # La revisión que llega como documento trae su decisión por cuenta en `changes`: una revocación o un cambio sin
        # fecha de ejecución es la misma señal que en la revisión en tabla.
        for ch in r.get("changes") or []:
            if norm(ch.get("decision") or "").startswith(CAMBIO_DE_ACCESO) and not fecha(ch.get("executed_on")):
                sis, usr = r.get("system") or "", ch.get("account") or ""
                al.append(alerta("access_change_not_executed", tx('{0} · {1}: la revisión del {2} decidió «{3}» y no hay fecha de ejecución', sis, usr, iso(d) or tx('sin fecha'), ch.get('decision')),
                                 r.get("source"), dias=(hoy - d).days if d else None, clave=f"revocacion:{norm(sis)}:{norm(usr)}"))
    # La revisión que llega como tabla (requerimiento 4.10): una fila por cuenta, con su decisión y la fecha en que se ejecutó.
    # Cuenta como revisión del sistema, y una revocación o un cambio sin fecha de ejecución es una señal.
    cambios = []
    carpeta = docs / "20-accesos"
    for f in sorted(carpeta.iterdir()) if carpeta.is_dir() else []:
        if not f.is_file() or f.suffix.lower() not in (".xlsx", ".csv") or f.name.startswith((".", "~$")):
            continue
        if norm(f.stem).startswith(IDENTIDADES_ARCHIVOS):   # las identidades de afuera tienen su propio lector
            continue
        t = Hoja(f, ["usuario", "decision"], ["sistema", "fecha_ejecucion", "fecha_revision", "estado", "rol", "revisor"], ALIAS_REVISION_ACCESOS,
                 cols.get("access_reviews"))
        if t.faltan:
            no_proc.append({"archivo": rel(f, docs), "motivo": tx('la revisión de accesos no trae {0}', ', '.join(t.faltan))})
            continue
        sis_nombre = re.match(r"([A-Za-z]+-[A-Za-z0-9]+(?:-\d+)?)_", f.name)
        m = FECHA_EN_NOMBRE.search(f.name)
        for x in t.filas:
            sis = x.get("sistema") or (sis_nombre[1] if sis_nombre else "")
            d = fecha(x.get("fecha_revision")) or (dt.date(int(m[1]), int(m[2]), int(m[3])) if m else None)
            if sis and d and d <= hoy and not any(r["fuente"] == rel(f, docs) for r in revs.get(norm(sis), [])):
                revs.setdefault(norm(sis), []).append({"fecha": d, "fuente": rel(f, docs), "revisor": x.get("revisor")})
            dec = norm(x["decision"])
            if dec.startswith(CAMBIO_DE_ACCESO) and not fecha(x.get("fecha_ejecucion")):
                cambios.append({"sistema": sis, "usuario": x["usuario"], "decision": x["decision"], "revision": iso(d), "estado": x.get("estado") or ""})
                al.append(alerta("access_change_not_executed", tx('{0} · {1}: la revisión del {2} decidió «{3}» y no hay fecha de ejecución', sis, x['usuario'], iso(d) or tx('sin fecha'), x['decision']) + (tx('; la cuenta figura «{0}»', x['estado']) if x.get("estado") else ""), t.cita(x, docs),
                                 dias=(hoy - d).days if d else None, clave=f"revocacion:{norm(sis)}:{norm(x['usuario'])}"))
    sistemas = []
    t = leer_tabla(docs, "00-referencia", ("sistemas",), ["sistema", "revision_dias"], ["criticidad", "responsable", "tipo"], ALIAS_SISTEMAS,
                   cols.get("systems"), no_proc, tx('la tabla de sistemas con la frecuencia de su revisión de accesos'))
    for x in t.filas if t else []:
        if not de_tipo(x, ES_SISTEMA):
            continue
        dias = dias_de(x["revision_dias"])
        hechas = sorted(revs.get(norm(x["sistema"]), []), key=lambda e: e["fecha"])
        ultima = hechas[-1] if hechas else None
        vence = ultima["fecha"] + dt.timedelta(days=dias) if ultima and dias else None
        sistemas.append({"sistema": x["sistema"], "cada_dias": dias, "ultima": iso(ultima["fecha"]) if ultima else None, "vence": iso(vence),
                         "responsable": x.get("responsable") or ""})
        if not dias:
            continue
        if not ultima:
            al.append(alerta("access_review_overdue", tx('{0}: ninguna revisión de accesos registrada; la tabla pide una cada {1} días', x['sistema'], dias),
                             t.cita(x, docs), responsable=x.get("responsable") or None, clave=f"accesos:{norm(x['sistema'])}"))
        elif vence < hoy:
            al.append(alerta("access_review_overdue", tx('{0}: la última revisión de accesos es del {1}; tocaba el {2}', x['sistema'], iso(ultima['fecha']), iso(vence)),
                             [t.cita(x, docs), {"archivo": ultima["fuente"]}], responsable=x.get("responsable") or None,
                             dias=(hoy - vence).days, clave=f"accesos:{norm(x['sistema'])}"))

    # 3 · Las evaluaciones de terceros críticos.
    evals: dict[str, list] = {}
    for r in ficha.get("third_party_assessments") or []:
        d = fecha(r.get("date"))
        if d and d <= hoy:
            evals.setdefault(norm(r.get("third_party")), []).append({"fecha": d, "fuente": r.get("source"), "resultado": r.get("result")})
    terceros = []
    t = leer_tabla(docs, "00-referencia", ("terceros", "sistemas_y_terceros"), ["tercero", "evaluacion_dias"], ["critico", "criticidad", "servicio", "tipo"],
                   ALIAS_TERCEROS, cols.get("third_parties"), no_proc, tx('el registro de terceros con la frecuencia de su evaluación'))
    niveles = {norm(v) for v in ((cfg.get("third_parties") or {}).get("critical_levels") or CRITICOS)}
    for x in t.filas if t else []:
        if not de_tipo(x, ES_TERCERO):
            continue
        critico = (si(x.get("critico")) if x.get("critico") not in (None, "") else
                   norm(x["criticidad"]) in niveles if x.get("criticidad") not in (None, "") else True)
        dias = dias_de(x["evaluacion_dias"])
        hechas = sorted(evals.get(norm(x["tercero"]), []), key=lambda e: e["fecha"])
        ultima = hechas[-1] if hechas else None
        vence = ultima["fecha"] + dt.timedelta(days=dias) if ultima and dias else None
        terceros.append({"tercero": x["tercero"], "servicio": x.get("servicio") or "", "critico": critico, "cada_dias": dias,
                         "ultima": iso(ultima["fecha"]) if ultima else None, "resultado": ultima["resultado"] if ultima else None, "vence": iso(vence)})
        if not critico or not dias:
            continue
        if not ultima:
            al.append(alerta("third_party_assessment_overdue", tx('{0}: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada {1} días', x['tercero'], dias),
                             t.cita(x, docs), clave=f"tercero:{norm(x['tercero'])}"))
        elif vence < hoy:
            al.append(alerta("third_party_assessment_overdue", tx('{0}: la última evaluación es del {1}; tocaba el {2}', x['tercero'], iso(ultima['fecha']), iso(vence)),
                             [t.cita(x, docs), {"archivo": ultima["fuente"]}], dias=(hoy - vence).days, clave=f"tercero:{norm(x['tercero'])}"))

    # 4 · Las aceptaciones de riesgo.
    riesgos = []
    t = leer_tabla(docs, "40-riesgos", ("registro_riesgos", "riesgos"), ["riesgo", "decision", "revision"], ["descripcion", "aceptado_por"],
                   ALIAS_RIESGOS, cols.get("risks"), no_proc, tx('el registro de riesgos'))
    for x in t.filas if t else []:
        acepta = norm(x["decision"]).startswith(("acept", "accept", "asum", "retener", "retain"))
        rev = fecha(x["revision"])
        riesgos.append({"riesgo": x["riesgo"], "descripcion": x.get("descripcion") or "", "decision": x["decision"],
                        "aceptado_por": x.get("aceptado_por") or "", "revision": iso(rev), "aceptado": acepta})
        if acepta and rev and rev < hoy:
            al.append(alerta("risk_acceptance_expired", tx('{0}{1}: aceptado{2} hasta el {3}, y no se volvió a revisar', x['riesgo'], ' · ' + x['descripcion'] if x.get('descripcion') else '', ' por ' + x['aceptado_por'] if x.get('aceptado_por') else '', iso(rev)),
                             t.cita(x, docs), responsable=x.get("aceptado_por") or None, dias=(hoy - rev).days, clave=f"riesgo:{norm(x['riesgo'])}"))
        elif acepta and not rev:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('fila {0}: el riesgo {1} está aceptado sin fecha de revisión', x['_fila'], x['riesgo'])})

    exc_ = excepciones(cfg, hoy)
    al += exc_["alertas"]
    no_proc += exc_["no_procesado"]
    idn_ = identidades(cfg, hoy)
    al += idn_["alertas"]
    no_proc += idn_["no_procesado"]
    partes = {
        "security-scan": {"evidencia": len(ficha.get("evidence") or []), "revisiones": len(ficha.get("access_reviews") or []),
                          "evaluaciones": len(ficha.get("third_party_assessments") or []), "excluidos": excl},
        "soa-status": {"controles": controles},
        "control-evidence": {"controles": [c for c in controles if c["aplicable"]]},
        "access-reviews": {"sistemas": sistemas, "cambios": cambios},
        "third-parties": {"terceros": terceros},
        "risk-register": {"riesgos": riesgos},
        "exceptions-check": {"excepciones": exc_["excepciones"]},
        "identity-check": {"invitados": idn_["invitados"], "conflictos": idn_["conflictos"], "sin": idn_["sin"],
                           "remotos": idn_["remotos"], "agentes": idn_["agentes"]},
    }
    vence = sorted(({"fecha": c["vence"], "que": tx('{0} · la evidencia vence', c['control']), "caso": c["control"], "estado": "pendiente", "comando": "control-evidence"}
                    for c in controles if c["vence"] and 0 <= (fecha(c["vence"]) - hoy).days <= 30)
                   , key=lambda v: (v["fecha"], v["que"]))
    vence += sorted(({"fecha": s["vence"], "que": tx('{0} · revisión de accesos', s['sistema']), "caso": s["sistema"], "estado": "pendiente", "comando": "access-reviews"}
                     for s in sistemas if s["vence"] and 0 <= (fecha(s["vence"]) - hoy).days <= 30), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "alexis", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas,
            "preguntas": ficha.get("questions") or [], "vence": vence}


# ================================================================ Guillermo · las vulnerabilidades

ALIAS_ACTIVOS = {"activo": ["activo", "activo_id", "id_activo", "asset_id", "host", "hostname", "asset", "nombre", "equipo"],
                 # La IP del activo: los escáneres lo identifican por ella cuando el inventario lo nombra por su hostname (CISO-14).
                 "ip": ["ip", "ip_address", "direccion_ip", "asset_ip_address"], "alcance": ["alcance", "en_alcance", "en_alcance_escaneo", "in_scope", "escanear"],
                 "criticidad": ["criticidad", "criticality"], "responsable": ["responsable", "owner", "dueno"], "tipo": ["tipo", "type"],
                 "producto": ["producto", "product", "software", "sistema_operativo", "os"], "version": ["version", "versión", "release"]}
ALIAS_SEGUIMIENTO = {"activo": ALIAS_ESCANER["activo"], "vulnerabilidad": ALIAS_ESCANER["vulnerabilidad"],
                     "estado": ["estado", "status", "state", "estado_remediacion", "estado_de_remediacion", "remediation_status", "estado_del_ticket"], "cierre": ["fecha_cierre", "cerrada_el", "closed_on", "resuelta_el", "cierre"],
                     "ticket": ["ticket", "caso", "id_ticket", "solicitud"],
                     "evidencia": ["evidencia", "evidence", "soporte", "evidencia_mitigacion", "mitigation_evidence"]}
# Lo que no tendrá parche (end-of-support): la mitigación de una vulnerabilidad del catálogo KEV y el
# activo cuyo producto ya no tiene soporte del fabricante.
MITIGADA = ("mitigada", "mitigado", "mitigated", "mitigacion_aplicada", "mitigation_applied")
ALIAS_FIN_SOPORTE = {"producto": ["producto", "product", "software", "sistema_operativo"], "version": ["version", "versión", "release"],
                     "fin_soporte": ["fin_soporte", "fin_de_soporte", "end_of_support", "end_of_life", "eol", "fin_soporte_extendido"],
                     "fuente": ["fuente", "source", "enlace", "url"]}
ALIAS_EXCEPCIONES = {"vulnerabilidad": ALIAS_ESCANER["vulnerabilidad"], "activo": ALIAS_ESCANER["activo"],
                     "vence": ["vence", "vencimiento", "valida_hasta", "expira", "expires", "expiration_date", "expiry_date", "valid_until", "vigencia_hasta", "vigente_hasta",
                               "vencimiento_excepcion", "vence_la_excepcion", "excepcion_vence", "exception_expiry"],
                     "aprobada_por": ["aprobada_por", "aprobo", "approved_by", "aprobador_excepcion", "aprobador"],
                     # En una sola tabla de seguimiento y excepciones, la columna que dice si la fila tiene una.
                     "tiene_excepcion": ["tiene_excepcion", "con_excepcion", "excepcion", "has_exception"]}
CERRADA = ("cerrada", "cerrado", "closed", "resuelta", "resuelto", "remediada", "remediado", "fixed", "corregida", "corregido")


def excepciones(cfg: dict, hoy: dt.date) -> dict:
    """Las excepciones a los controles (policy-exceptions), en `10-controles/excepciones.*`: excepción,
    control, responsable, aprobada_por, vence, estado y control compensatorio. Una excepción vigente
    más allá de su vencimiento, sin aprobación o sin responsable es una señal; una cerrada no."""
    docs = cfg["_docs"]
    out = {"excepciones": [], "alertas": [], "no_procesado": []}
    f = N.buscar(docs / "10-controles", "excepciones")
    if not f:
        return out
    t = N.Tabla(f[0], ["excepcion", "control"], ["responsable", "aprobada_por", "vence", "estado", "compensatorio"], (cfg.get("columns") or {}).get("exceptions"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    for x in t.filas:
        cerrada = norm(x.get("estado") or "").startswith(("cerrad", "closed", "retirad", "levantad", "encerrad"))
        ve = fecha(x.get("vence"))
        out["excepciones"].append({"excepcion": x["excepcion"], "control": x["control"], "responsable": x.get("responsable") or None,
                                   "aprobada_por": x.get("aprobada_por") or None, "vence": iso(ve), "estado": "cerrada" if cerrada else "vigente",
                                   "compensatorio": x.get("compensatorio") or None})
        if cerrada:
            continue
        cita = t.cita(x, docs)
        k = norm(x["excepcion"])
        if ve and ve < hoy:
            out["alertas"].append(alerta("exception_expired", tx('{0} ({1}): venció el {2} y sigue vigente', x['excepcion'], x['control'], iso(ve)), cita,
                                         responsable=x.get("responsable") or None, dias=(hoy - ve).days, clave=f"excepcion:{k}"))
        if not (x.get("aprobada_por") or "").strip():
            out["alertas"].append(alerta("exception_without_approval", tx('{0} ({1}): no registra quién la aprobó', x['excepcion'], x['control']), cita,
                                         responsable=x.get("responsable") or None, clave=f"aprobacion:{k}"))
        if not (x.get("responsable") or "").strip():
            out["alertas"].append(alerta("exception_without_owner", tx('{0} ({1}): no tiene responsable', x['excepcion'], x['control']), cita, clave=f"responsable:{k}"))
    return out


# Las identidades de afuera (external-identities): la exportación de usuarios del directorio —la
# de Microsoft Entra ID, F-12—, el registro de invitados y las facultades de pago, en `20-accesos/`.
IDENTIDADES_ARCHIVOS = ("usuarios", "invitados", "facultades_pago", "accesos_remotos", "agentes_ia")
ALIAS_REMOTOS = {"tercero": ["tercero", "proveedor", "vendor", "third_party"], "sistema": ["sistema", "equipo", "activo", "system", "asset"],
                 "tipo": ["tipo", "type", "entorno"], "habilitado": ["habilitado", "activo", "enabled", "estado"],
                 "aprobado_por": ["aprobado_por", "aprobo", "approved_by", "autorizado_por"], "vence": ["vence", "vencimiento", "hasta", "expiry", "expira"]}
ALIAS_AGENTES = {"agente": ["agente", "agent", "nombre", "agente_ia"], "dueno": ["dueno", "responsable", "owner", "propietario"],
                 "identidad": ["identidad", "cuenta", "identity", "service_principal", "cuenta_de_servicio"],
                 "permisos": ["permisos", "alcance", "scopes", "permissions"], "registro": ["registro_actividad", "registro", "logs", "bitacora", "activity_log"],
                 "estado": ["estado", "status"]}
ALIAS_USUARIOS = {"cuenta": ["userprincipalname", "user_principal_name", "cuenta", "usuario", "upn", "correo"],
                  "tipo": ["usertype", "user_type", "tipo", "tipo_de_usuario"],
                  "nombre": ["displayname", "display_name", "nombre"],
                  "habilitada": ["accountenabled", "account_enabled", "habilitada", "activa", "enabled"],
                  "ultimo": ["last_interactive_sign_in_date", "signinactivity", "sign_in_activity", "ultimo_inicio_de_sesion", "ultimo_ingreso"]}
ALIAS_INVITADOS = {"cuenta": ["cuenta", "usuario", "userprincipalname", "invitado", "correo"],
                   "patrocinador": ["patrocinador", "sponsor", "responsable", "dueno"],
                   "vence": ["vence", "vencimiento", "expira", "expiry", "hasta"]}
ALIAS_FACULTADES = {"identidad": ["identidad", "usuario", "cuenta", "tercero", "identity"],
                    "sistema": ["sistema", "aplicacion", "system"],
                    "inicia": ["inicia", "crea", "initiates", "origina"],
                    "aprueba": ["aprueba", "approves", "autoriza"]}
SI = ("si", "sí", "s", "x", "yes", "y", "true", "verdadero", "1")


def _fecha_dentro(v) -> dt.date | None:
    """Una fecha, o la primera fecha ISO dentro de un valor compuesto: Entra exporta el último inicio
    de sesión como la propiedad signInActivity entera."""
    d = fecha(v)
    if d or not v:
        return d
    m = re.search(r"(\d{4}-\d{2}-\d{2})", str(v))
    return fecha(m.group(1)) if m else None


def identidades(cfg: dict, hoy: dt.date) -> dict:
    docs = cfg["_docs"]
    out = {"invitados": [], "conflictos": [], "alertas": [], "no_procesado": [], "sin": []}
    dias = int((cfg.get("identity") or {}).get("guest_inactive_days", 90))
    cols = cfg.get("columns") or {}
    registro = {}
    fr = N.buscar(docs / "20-accesos", "invitados")
    if fr:
        t = Hoja(fr[0], ["cuenta"], ["patrocinador", "vence"], ALIAS_INVITADOS, cols.get("guests"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        for x in t.filas:
            registro[norm(x["cuenta"])] = (x, t.cita(x, docs))
    else:
        out["sin"].append("invitados")
    fu = N.buscar(docs / "20-accesos", "usuarios")
    if fu:
        t = Hoja(fu[0], ["cuenta", "tipo"], ["nombre", "habilitada", "ultimo"], ALIAS_USUARIOS, cols.get("users"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            con_ultimo = "ultimo" in t.mapa
            for x in t.filas:
                if norm(x.get("tipo") or "") != "guest":
                    continue
                if norm(x.get("habilitada") or "true") in ("false", "falso", "no", "0", "deshabilitada"):
                    continue
                cuenta, cita, k = x["cuenta"], t.cita(x, docs), norm(x["cuenta"])
                ult = _fecha_dentro(x.get("ultimo")) if con_ultimo else None
                reg = registro.get(k)
                patro = (reg[0].get("patrocinador") or "").strip() if reg else ""
                ve = fecha(reg[0].get("vence")) if reg else None
                out["invitados"].append({"cuenta": cuenta, "ultimo": iso(ult), "patrocinador": patro or None, "vence": iso(ve)})
                if con_ultimo and (not ult or (hoy - ult).days > dias):
                    texto = (tx('{0}: invitado habilitado sin inicio de sesión desde el {1}; el umbral es de {2} días', cuenta, iso(ult), dias) if ult
                             else tx('{0}: invitado habilitado que nunca inició sesión', cuenta))
                    out["alertas"].append(alerta("guest_account_inactive", texto, cita, dias=(hoy - ult).days if ult else None, clave=f"inactivo:{k}"))
                if not reg:
                    out["alertas"].append(alerta("guest_account_unowned", tx('{0}: invitado habilitado que no está en el registro de invitados', cuenta), cita, clave=f"invitado:{k}"))
                elif not patro:
                    out["alertas"].append(alerta("guest_account_unowned", tx('{0}: invitado sin patrocinador en el registro', cuenta), [cita, reg[1]], clave=f"invitado:{k}"))
                elif ve and ve < hoy:
                    out["alertas"].append(alerta("guest_account_unowned", tx('{0}: el registro lo daba de alta hasta el {1} y sigue habilitado', cuenta, iso(ve)),
                                                 [cita, reg[1]], responsable=patro, dias=(hoy - ve).days, clave=f"invitado:{k}"))
            if not con_ultimo:
                out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('la exportación no trae el último inicio de sesión: la inactividad de los invitados no se compara')})
    else:
        out["sin"].append("usuarios")
    ff = N.buscar(docs / "20-accesos", "facultades_pago")
    if ff:
        t = Hoja(ff[0], ["identidad", "inicia", "aprueba"], ["sistema"], ALIAS_FACULTADES, cols.get("payment_duties"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                if norm(x.get("inicia") or "") in SI and norm(x.get("aprueba") or "") in SI:
                    sis = x.get("sistema") or "—"
                    out["conflictos"].append({"identidad": x["identidad"], "sistema": sis})
                    out["alertas"].append(alerta("payment_sod_conflict", tx('{0} puede iniciar y aprobar pagos en {1}', x['identidad'], sis), t.cita(x, docs),
                                                 clave=f"pagos:{norm(x['identidad'])}:{norm(sis)}"))
    else:
        out["sin"].append("facultades-pago")
    # El acceso remoto de un tercero a un sistema —incluidos los equipos operativos y conectados—.
    out["remotos"], out["agentes"] = [], []
    fr = N.buscar(docs / "20-accesos", "accesos_remotos")
    if fr:
        t = Hoja(fr[0], ["tercero", "sistema"], ["tipo", "habilitado", "aprobado_por", "vence"], ALIAS_REMOTOS, cols.get("vendor_remote_access"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                if norm(x.get("habilitado") or "si") in ("no", "false", "falso", "0", "deshabilitado", "inactivo", "revocado"):
                    continue
                ve, apr = fecha(x.get("vence")), (x.get("aprobado_por") or "").strip()
                out["remotos"].append({"tercero": x["tercero"], "sistema": x["sistema"], "tipo": x.get("tipo") or "", "aprobado_por": apr or None, "vence": iso(ve)})
                faltas = ([tx('sin quién lo aprobó')] if not apr else []) + ([tx('sin vencimiento')] if not ve else []) + ([tx('vencido el {0}', iso(ve))] if ve and ve < hoy else [])
                if faltas:
                    out["alertas"].append(alerta("vendor_remote_access_uncontrolled", tx('{0} → {1}{2}: acceso remoto habilitado {3}', x['tercero'], x['sistema'], f" ({x['tipo']})" if x.get('tipo') else '', ', '.join(faltas)),
                                                 t.cita(x, docs), dias=(hoy - ve).days if ve and ve < hoy else None, clave=f"remoto:{norm(x['tercero'])}:{norm(x['sistema'])}"))
    # Los agentes de IA de la organización: cada uno con su dueño, su identidad propia y su registro de actividad.
    fa = N.buscar(docs / "20-accesos", "agentes_ia")
    if fa:
        t = Hoja(fa[0], ["agente"], ["dueno", "identidad", "permisos", "registro", "estado"], ALIAS_AGENTES, cols.get("ai_agents"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                if norm(x.get("estado") or "").startswith(("retirad", "inactiv", "baja", "retired")):
                    continue
                dueno, ident = (x.get("dueno") or "").strip(), (x.get("identidad") or "").strip()
                reg = norm(x.get("registro") or "") in SI
                out["agentes"].append({"agente": x["agente"], "dueno": dueno or None, "identidad": ident or None, "permisos": x.get("permisos") or None, "registro": reg})
                faltas = ([tx('sin dueño')] if not dueno else []) + ([tx('sin identidad propia')] if not ident else []) + ([tx('sin registro de su actividad')] if not reg else [])
                if faltas:
                    out["alertas"].append(alerta("ai_agent_without_controls", tx('{0}: agente de IA en uso {1}', x['agente'], ', '.join(faltas)), t.cita(x, docs),
                                                 responsable=dueno or None, clave=f"agente:{norm(x['agente'])}"))
    return out


def pentest(cfg: dict, hoy: dt.date) -> dict:
    """Los hallazgos de las pruebas de penetración, en `60-remediacion/pentest.*`: hallazgo, prueba,
    severidad, informe (la fecha del informe), estado, cierre y retest (la fecha de la nueva prueba
    que confirmó el cierre). Cada hallazgo abierto contra el plazo de su severidad, el mismo de
    `vulnerability.sla_days`, y cada cierre contra su retest."""
    docs = cfg["_docs"]
    out = {"hallazgos": [], "alertas": [], "no_procesado": []}
    f = N.buscar(docs / "60-remediacion", "pentest")
    if not f:
        return out
    t = N.Tabla(f[0], ["hallazgo", "severidad", "informe"], ["prueba", "estado", "cierre", "retest", "responsable"], (cfg.get("columns") or {}).get("pentest"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    sla = plazos(cfg, "vulnerability", "sla_days")
    for x in t.filas:
        sev = SEV_SINONIMOS.get(norm(x["severidad"]))
        inf, cie, ret = fecha(x["informe"]), fecha(x.get("cierre")), fecha(x.get("retest"))
        cerrado = norm(x.get("estado") or "").startswith(("cerrad", "closed", "remediad", "corregid", "fechad", "resolvid")) or bool(cie)
        d = sla.get(sev)
        tope = inf + dt.timedelta(days=int(d)) if inf and d is not None else None
        out["hallazgos"].append({"hallazgo": x["hallazgo"], "prueba": x.get("prueba"), "severidad": sev or x["severidad"], "informe": iso(inf),
                                 "estado": x.get("estado") or ("cerrado" if cerrado else "abierto"), "vence": iso(tope), "retest": iso(ret)})
        cita = t.cita(x, docs)
        if not cerrado and tope and tope < hoy:
            out["alertas"].append(alerta("pentest_finding_past_sla", f"{x['hallazgo']} ({sev or x['severidad']}" + (f", {x['prueba']}" if x.get("prueba") else "")
                                         + tx('): reportado el {0}, sigue abierto y el plazo de la política venció el {1}', iso(inf), iso(tope)),
                                         cita, responsable=x.get("responsable") or None, dias=(hoy - tope).days, clave=f"pentest:{norm(x['hallazgo'])}"))
        if cerrado and not ret:
            out["alertas"].append(alerta("pentest_closed_without_retest", tx('{0}: está cerrado y ninguna nueva prueba confirma el cierre', x['hallazgo']),
                                         cita, responsable=x.get("responsable") or None, clave=f"retest:{norm(x['hallazgo'])}"))
    return out


def respaldos(cfg: dict, hoy: dt.date) -> dict:
    """Los respaldos contra el punto de recuperación de cada sistema. En `90-continuidad/`: `bia.*`
    (sistema, rpo_horas; rto_horas) —el análisis de impacto— y `respaldos.*` (sistema, fecha, hora,
    resultado) —la bitácora de la herramienta de respaldo—. Entre dos respaldos exitosos de un
    sistema no puede pasar más que su RPO, ni entre el último y el corte del periodo."""
    docs = cfg["_docs"]
    out = {"sistemas": [], "alertas": [], "no_procesado": []}
    fb, fr = N.buscar(docs / "90-continuidad", "bia"), N.buscar(docs / "90-continuidad", "respaldos")
    if not fb or not fr:
        return out
    tb = N.Tabla(fb[0], ["sistema", "rpo_horas"], ["rto_horas"], (cfg.get("columns") or {}).get("bia"))
    tr = N.Tabla(fr[0], ["sistema", "fecha", "resultado"], ["hora"], (cfg.get("columns") or {}).get("backups"))
    for x in (tb, tr):
        if x.faltan:
            out["no_procesado"].append({"archivo": rel(x.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(x.faltan))})
    if tb.faltan or tr.faltan:
        return out
    exitos: dict[str, list] = {}
    for x in tr.filas:
        if norm(x["resultado"]).startswith(("exit", "ok", "success", "complet", "sucesso", "conclu")):
            d = fecha(x["fecha"])
            if d:
                h = str(x.get("hora") or "00:00")
                m = re.match(r"(\d{1,2}):(\d{2})", h)
                cuando = dt.datetime(d.year, d.month, d.day, int(m.group(1)) if m else 0, int(m.group(2)) if m else 0)
                exitos.setdefault(norm(x["sistema"]), []).append((cuando, x))
    corte = dt.datetime(hoy.year, hoy.month, hoy.day)
    for x in tb.filas:
        s, rpo = norm(x["sistema"]), numero(x["rpo_horas"])
        if rpo is None:
            continue
        hs = sorted(exitos.get(s, []), key=lambda z: z[0])
        peor, donde = 0.0, None
        for (a1, _x1), (a2, x2) in zip(hs, hs[1:]):
            g = (a2 - a1).total_seconds() / 3600
            if g > peor:
                peor, donde = g, (a1, a2, x2)
        if hs:
            g = (corte - hs[-1][0]).total_seconds() / 3600
            if g > peor:
                peor, donde = g, (hs[-1][0], corte, hs[-1][1])
        out["sistemas"].append({"sistema": x["sistema"], "rpo_horas": rpo, "respaldos_exitosos": len(hs), "mayor_brecha_horas": round(peor, 1) if hs else None})
        if not hs:
            out["alertas"].append(alerta("backup_gap_over_rpo", tx('{0}: el análisis de impacto le da un RPO de {1:g} horas y la bitácora no trae ningún respaldo exitoso', x['sistema'], rpo),
                                         tb.cita(x, docs), clave=f"respaldo:{s}"))
        elif peor > rpo:
            out["alertas"].append(alerta("backup_gap_over_rpo", tx('{0}: pasaron {1:.1f} horas sin respaldo exitoso (del {2:%Y-%m-%d %H:%M} al {3:%Y-%m-%d %H:%M}) y su RPO es de {4:g} horas', x['sistema'], peor, donde[0], donde[1], rpo), [tb.cita(x, docs), tr.cita(donde[2], docs)], clave=f"respaldo:{s}"))
    return out


def guillermo(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _pais(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "guillermo", periodo)
    problemas = [tx('questions[{0}]: lleva question y answer', i) for i, q in enumerate(ficha.get("questions") or []) if not (q.get("question") and q.get("answer"))]
    excl = excluidos(docs, cfg)
    al: list[dict] = []
    no_proc: list[dict] = list(excl)
    cols = cfg.get("columns") or {}
    sla = plazos(cfg, "vulnerability", "sla_days")
    publicar = bool((cfg.get("vulnerability") or {}).get("publish"))
    kev, kev_archivo = catalogo_kev(docs, no_proc)
    scans = [e for e in escaneos(docs, cfg, no_proc, excl) if e["fecha"] <= hoy]

    # Lo abierto: lo que encontró el último escaneo de cada activo.
    ultimo: dict[str, dict] = {}
    vistos_sin_cobertura: set = set()
    for e in scans:
        # Una exportación que solo lista vulnerabilidades (Defender, F-09) es el estado de todos los
        # equipos que ha listado: el que ya no aparece no tiene ninguna abierta.
        if not e["cubre"]:
            vistos_sin_cobertura |= e["activos"]
        for a in (e["activos"] if e["cubre"] else vistos_sin_cobertura):
            ultimo[a] = e
    primera: dict[tuple, dt.date] = {}
    for e in scans:
        for x in e["filas"]:
            if x["sev"] in (None, "ninguna"):
                continue
            k = (x["a"], x["vuln"])
            d = min(filter(None, [x["primera"], e["fecha"]]))
            primera[k] = min(primera.get(k, d), d)
    abiertas = {}
    for a, e in ultimo.items():
        for x in e["filas"]:
            if x["a"] == a and x["sev"] not in (None, "ninguna"):
                abiertas[(a, x["vuln"])] = dict(x, escaneo=e["archivo"], fecha_escaneo=e["fecha"], desde=primera[(a, x["vuln"])])

    # Las excepciones aprobadas.
    excepciones = []
    # El seguimiento y las excepciones nombran el activo por su código; el escaneo, por su IP o su nombre.
    equiv: dict[str, str] = {}
    for e in scans:
        equiv.update(e.get("ids") or {})

    def canon(v) -> str:
        n = norm(v)
        return equiv.get(n, n)
    t = leer_tabla(docs, "60-remediacion", ("excepciones", "remediacion_y_excepciones", "seguimiento_y_excepciones"), ["vulnerabilidad", "vence"],
                   ["activo", "aprobada_por", "tiene_excepcion"], ALIAS_EXCEPCIONES,
                   cols.get("exceptions"), no_proc, tx('el registro de excepciones'))   # sin columnas, se dice (CISO-15)
    for x in t.filas if t else []:
        if (x.get("tiene_excepcion") not in (None, "") and not si(x["tiene_excepcion"])) or x.get("vence") in (None, ""):
            continue
        excepciones.append({"vuln": vuln_id(x["vulnerabilidad"]), "a": canon(x.get("activo")) if x.get("activo") else "", "activo": x.get("activo") or "",
                            "vence": fecha(x["vence"]), "aprobada_por": x.get("aprobada_por") or "", "cita": t.cita(x, docs)})

    def excepcion(a: str, v: str) -> dict | None:
        return next((x for x in excepciones if x["vuln"] == v and x["a"] in ("", a)), None)

    t = leer_tabla(docs, "60-remediacion", ("seguimiento", "remediacion"), ["activo", "vulnerabilidad", "estado"], ["cierre", "ticket", "evidencia"],
                   ALIAS_SEGUIMIENTO, cols.get("tracker"), no_proc, tx('el seguimiento de la remediación'))
    # Las mitigaciones: una vulnerabilidad KEV mitigada con su evidencia no se cuenta como vencida.
    mitigadas = {(canon(x["activo"]), vuln_id(x["vulnerabilidad"])): x for x in (t.filas if t else []) if norm(x["estado"]) in MITIGADA}
    # 1 · El plazo de cada severidad, y 2 · lo del catálogo KEV.
    filas = []
    for (a, v), x in sorted(abiertas.items()):
        edad = (hoy - x["desde"]).days
        plazo = sla.get(x["sev"])
        exc = excepcion(a, v)
        vigente = bool(exc and exc["vence"] and exc["vence"] >= hoy)
        en_kev = [c for c in (x["cves"] or ([v] if CVE.fullmatch(v) else [])) if c in kev]
        filas.append({"activo": x["activo"], "vulnerabilidad": v, "titulo": x["titulo"], "severidad": x["sev"], "desde": iso(x["desde"]),
                      "dias": edad, "plazo": plazo, "excepcion": iso(exc["vence"]) if exc else None, "kev": en_kev,
                      "kev_vence": iso(kev[en_kev[0]]["vence"]) if en_kev else None})
        if plazo is not None and edad > plazo and not vigente:
            al.append(alerta("vuln_past_sla", tx('{0} · {1}{2}: {3}, abierta desde el {4} ({5} días) y la política da {6} días', x['activo'], v, ' · ' + x['titulo'] if x['titulo'] else '', x['sev'], iso(x['desde']), edad, int(plazo)), x["cita"], dias=edad - int(plazo), clave=f"sla:{a}:{v}"))
        for c in en_kev:
            k = kev[c]
            mit = mitigadas.get((a, c))
            if mit and (mit.get("evidencia") or "").strip():
                continue
            if k["vence"] and k["vence"] < hoy:
                al.append(alerta("kev_past_due", tx('{0} · {1}: está en el catálogo KEV desde el {2} con corrección al {3}, y el escaneo del {4} la sigue encontrando', x['activo'], c, iso(k['agregada']), iso(k['vence']), iso(x['fecha_escaneo']))
                                 + (tx(' · uso conocido en ransomware') if norm(k.get("ransomware")) == "known" else ""),
                                 [x["cita"], k["cita"]], dias=(hoy - k["vence"]).days, clave=f"kev:{a}:{c}"))

    # 3 · Las excepciones vencidas sobre lo que sigue abierto.
    for exc in excepciones:
        if not exc["vence"] or exc["vence"] >= hoy:
            continue
        sigue = [x for (a, v), x in abiertas.items() if v == exc["vuln"] and exc["a"] in ("", a)]
        if sigue:
            donde = exc["activo"] or tx('todos los activos')
            al.append(alerta("vuln_exception_expired", tx('{0} en {1}: la excepción venció el {2} y la vulnerabilidad sigue abierta en {3}', exc['vuln'], donde, iso(exc['vence']), ', '.join(sorted(x['activo'] for x in sigue))), [exc["cita"]] + [x["cita"] for x in sigue[:2]],
                             responsable=exc["aprobada_por"] or None, dias=(hoy - exc["vence"]).days,
                             clave=f"excepcion:{exc['vuln']}:{exc['a'] or 'todos'}"))

    # 4 · Lo cerrado sin un escaneo que lo pruebe.
    cierres = []
    for x in t.filas if t else []:
        if norm(x["estado"]) not in CERRADA:
            continue
        a, v, cerro = canon(x["activo"]), vuln_id(x["vulnerabilidad"]), fecha(x.get("cierre"))
        if not cerro:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('fila {0}: cerrada sin fecha de cierre', x['_fila'])})
            continue
        # Una exportación que no dice qué equipos se escanearon (Defender, F-09) prueba el cierre si ya no
        # trae la vulnerabilidad en ese activo.
        despues = [e for e in scans if e["fecha"] > cerro and (a in e["activos"] or not e["cubre"])]
        sigue = next((e for e in despues if any(y["a"] == a and y["vuln"] == v and y["sev"] not in (None, "ninguna") for y in e["filas"])), None)
        cierres.append({"ticket": x.get("ticket") or "", "activo": x["activo"], "vulnerabilidad": v, "cerrada": iso(cerro),
                        "escaneo_posterior": iso(despues[0]["fecha"]) if despues else None, "sigue": iso(sigue["fecha"]) if sigue else None})
        caso = f"{x.get('ticket') + ' · ' if x.get('ticket') else ''}{x['activo']} · {v}"
        if not despues:
            al.append(alerta("vuln_closed_without_rescan", tx('{0}: figura cerrada el {1} y ningún escaneo posterior incluye el activo', caso, iso(cerro)),
                             t.cita(x, docs), dias=(hoy - cerro).days, clave=f"cierre:{a}:{v}"))
        elif sigue:
            al.append(alerta("vuln_closed_without_rescan", tx('{0}: figura cerrada el {1} y el escaneo del {2} la sigue encontrando', caso, iso(cerro), iso(sigue['fecha'])),
                             [t.cita(x, docs), {"archivo": sigue["archivo"]}], dias=(hoy - cerro).days, clave=f"cierre:{a}:{v}"))

    # 5 · Los activos del inventario sin escaneo en la ventana.
    ventana = int(umbral(cfg, "scan_window_days"))
    desde = hoy - dt.timedelta(days=ventana)
    cobertura = []
    inv = leer_tabla(docs, "00-referencia", ("inventario", "activos"), ["activo"], ["ip", "alcance", "criticidad", "responsable", "tipo", "producto", "version"], ALIAS_ACTIVOS,
                     cols.get("assets"), no_proc, tx('el inventario de activos'))
    # Solo cuentan las exportaciones que dicen qué equipos se escanearon: la de Defender lista
    # vulnerabilidades, y un equipo sin ninguna no aparece en ella (F-09).
    cubren = [e for e in scans if e["cubre"]]
    if scans and not cubren:
        no_proc.append({"archivo": "50-escaneos/", "motivo": tx('las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados: la cobertura del inventario no se calcula sin otra exportación que lo diga')})
    inventariados = {norm(x["activo"]) for x in (inv.filas if inv else [])} | {norm(x.get("ip")) for x in (inv.filas if inv else []) if x.get("ip")}
    for x in inv.filas if inv and (cubren or not scans) else []:
        a = norm(x["activo"])
        if x.get("alcance") not in (None, "") and not si(x["alcance"]):
            continue
        ip = norm(x.get("ip")) if x.get("ip") else None
        visto = max((e["fecha"] for e in cubren if a in e["activos"] or (ip and ip in e["activos"])), default=None)
        cobertura.append({"activo": x["activo"], "criticidad": x.get("criticidad") or "", "ultimo_escaneo": iso(visto),
                          "en_ventana": bool(visto and visto >= desde)})
        if not visto or visto < desde:
            al.append(alerta("asset_not_scanned", f"{x['activo']}: " + (tx('el último escaneo que lo incluye es del {0}', iso(visto)) if visto else tx('ningún escaneo lo incluye'))
                             + tx('; la ventana es de {0} días', ventana), inv.cita(x, docs), responsable=x.get("responsable") or None,
                             dias=(hoy - visto).days if visto else None, clave=f"cobertura:{a}"))
    fuera = sorted({x["activo"] for e in scans for x in e["filas"] if x["a"] not in inventariados}) if inv else []
    # Un activo que la red tiene y el inventario no: lo encontró un escaneo de la ventana y nadie lo
    # registró —el sistema heredado de una adquisición, el equipo que alguien conectó—.
    if inv:
        vistos = {}
        for e in scans:
            if e["fecha"] < desde:
                continue
            codigos = {}
            for k_, v_ in (e.get("ids") or {}).items():          # el nombre del escáner y el código del inventario (CISO-14)
                codigos.setdefault(v_, set()).add(k_)
            for x in e["filas"]:
                if x["a"] not in inventariados and not (codigos.get(x["a"], set()) & inventariados):
                    vistos.setdefault(x["a"], (x["activo"], e))
        for a_, (nom, e) in sorted(vistos.items()):
            al.append(alerta("asset_not_in_inventory", tx('{0}: el escaneo del {1} lo encontró en la red y no está en el inventario de activos', nom, iso(e['fecha'])),
                             [{"archivo": e["archivo"]}, inv.cita(inv.filas[0], docs) if inv.filas else {"archivo": rel(inv.ruta, docs)}], clave=f"inventario:{a_}"))

    # 6 · Lo que no tendrá parche: las mitigaciones KEV sin evidencia y los activos fuera de soporte.
    sin_parche = {"mitigaciones": [], "fin_soporte": [], "sin_referencia": False}
    for (a, v), x in sorted(mitigadas.items()):
        ev = (x.get("evidencia") or "").strip()
        en_kev = v in kev
        sin_parche["mitigaciones"].append({"activo": x["activo"], "vulnerabilidad": v, "kev": en_kev, "evidencia": ev or None})
        if en_kev and not ev:
            al.append(alerta("kev_mitigated_without_evidence", tx('{0} · {1}: está en el catálogo KEV y figura mitigada sin evidencia de la mitigación en ese activo', x['activo'], v),
                             [t.cita(x, docs), kev[v]["cita"]], clave=f"mitigada:{a}:{v}"))
    patrones_fin = ("fin_de_soporte", "fin_soporte", "ciclo_de_vida", "end_of_life")
    ref = leer_tabla(docs, "00-referencia", patrones_fin, ["producto", "fin_soporte"], ["version", "fuente"],
                     ALIAS_FIN_SOPORTE, cols.get("end_of_support"), no_proc, tx('la tabla de fin de soporte')) if inv and hallar(docs / "00-referencia", *patrones_fin) else None
    if inv and not ref:
        sin_parche["sin_referencia"] = True
    ciclos = []
    for r in ref.filas if ref else []:
        fin = fecha(r.get("fin_soporte"))
        if not fin:
            continue
        if not (r.get("fuente") or "").strip():
            no_proc.append({"archivo": rel(ref.ruta, docs), "motivo": tx('fila {0}: {1} sin la fuente de su fin de soporte; no se compara', r['_fila'], r['producto'])})
            continue
        ciclos.append((norm(r["producto"]), norm(r.get("version") or ""), fin, r))
    for x in inv.filas if inv and ciclos else []:
        prod, ver = norm(x.get("producto") or ""), norm(x.get("version") or "")
        if not prod or (x.get("alcance") not in (None, "") and not si(x["alcance"])):
            continue
        m = next((c for c in ciclos if c[0] == prod and (not c[1] or ver.startswith(c[1]))), None)
        if not m:
            continue
        sin_parche["fin_soporte"].append({"activo": x["activo"], "producto": x.get("producto"), "version": x.get("version") or "", "fin": iso(m[2]),
                                          "vencido": m[2] < hoy, "fuente": m[3].get("fuente")})
        if m[2] < hoy:
            al.append(alerta("asset_end_of_life", tx('{0}: {1} {2} sin soporte del fabricante desde el {3}', x['activo'], x.get('producto'), x.get('version') or '', iso(m[2])).replace('  ', ' '),
                             [inv.cita(x, docs), ref.cita(m[3], docs)], responsable=x.get("responsable") or None, dias=(hoy - m[2]).days,
                             clave=f"fin_soporte:{norm(x['activo'])}"))

    fuentes = ["F-05"] + (["F-06"] if kev else []) + sorted({e["fuente"] for e in scans if e["fuente"]})
    pt_ = pentest(cfg, hoy)
    al += pt_.pop("alertas")
    no_proc += pt_.pop("no_procesado")
    partes = {
        "pentest-check": dict(pt_, plazos={s: sla.get(s) for s in SEVERIDADES}),
        "vuln-scan": {"escaneos": [{"archivo": e["archivo"], "fecha": iso(e["fecha"]), "activos": len(e["activos"]), "formato": e["formato"], "fuente": e["fuente"],
                                    "hallazgos": sum(1 for x in e["filas"] if x["sev"] not in (None, "ninguna"))} for e in scans],
                      "kev": {"archivo": kev_archivo, "entradas": len(kev)}, "abiertas": len(abiertas), "excluidos": excl,
                      "fuentes": fuentes, "publicar": publicar},
        "vuln-sla": {"abiertas": filas, "plazos": {s: sla.get(s) for s in SEVERIDADES}, "excepciones": [
            {"vulnerabilidad": x["vuln"], "activo": x["activo"] or "todos", "vence": iso(x["vence"]), "aprobada_por": x["aprobada_por"]} for x in excepciones],
            "fuentes": ["F-05"], "publicar": publicar},
        "kev-check": {"en_kev": [f for f in filas if f["kev"]], "kev": {"archivo": kev_archivo, "entradas": len(kev)}, "fuentes": ["F-06"], "publicar": publicar},
        "scan-coverage": {"activos": cobertura, "ventana": ventana, "fuera_de_inventario": fuera, "cierres": cierres, "publicar": publicar},
        "unpatchable-check": dict(sin_parche, publicar=publicar),
    }
    vence = sorted(({"fecha": iso(x["desde"] + dt.timedelta(days=int(sla[x["sev"]]))), "que": tx('{0} · {1} · plazo de {2}', x['activo'], v, x['sev']),
                     "caso": v, "estado": "pendiente", "comando": "vuln-sla"}
                    for (a, v), x in abiertas.items() if sla.get(x["sev"]) is not None
                    and 0 <= (x["desde"] + dt.timedelta(days=int(sla[x["sev"]])) - hoy).days <= 15), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "guillermo", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(scans[-1]["fecha"]) if scans else iso(hoy), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas,
            "preguntas": ficha.get("questions") or [], "vence": vence if publicar else []}


# ================================================================ Amparo · la respuesta y la recuperación

ALIAS_MATRIZ = {"destinatario": ["destinatario", "a_quien", "notificar_a", "recipient", "autoridad", "destinatario_alcance", "destinatario_notificacion"],
                "cuando": ["cuando", "condicion", "aplica", "when", "si", "evento", "evento_prueba", "tipo_de_incidente", "tipo_evento"],
                "plazo_horas": ["plazo_horas", "horas", "plazo", "deadline_hours", "plazo_fecha_programada", "plazo_notificacion_horas"],
                "severidad": ["severidad", "severity"],
                "categoria": ["categoria", "tipo_de_fila", "seccion"],
                # Un plazo en días hábiles, como el de la autoridad de datos de Brasil (tres días úteis).
                "plazo_dias_habiles": ["plazo_dias_habiles", "dias_habiles", "prazo_dias_uteis", "dias_uteis", "deadline_business_days"],
                "norma": ["norma", "fuente", "regulacion", "base", "articulo_norma"]}
ALIAS_CALENDARIO = {"prueba": ["prueba", "nombre", "test", "plan", "evento_prueba", "tipo_prueba"], "tipo": ["tipo", "type"], "frecuencia_dias": ["frecuencia_dias", "cada_dias", "frecuencia", "periodicidad"],
                    "programada": ["fecha_programada", "programada", "plazo_fecha_programada", "prueba_continuidad_fecha", "scheduled", "fecha"],
                    "sistema": ["sistema", "system", "respaldo", "destinatario_alcance", "alcance"], "responsable": ["responsable", "owner"],
                    "categoria": ["categoria", "tipo_de_fila", "seccion"]}


# Una sola tabla con la matriz de notificaciones y el calendario de continuidad, una columna dice de cuál es
# cada fila (CISO-19). El evento y el plazo vienen en palabras: «Incidente crítico (P1)», «dentro de las 2 horas».
def cuando_de(v) -> str | None:
    n = norm(v)
    if n in CUANDO:
        return CUANDO[n]
    if re.search(r"datos_personales|brecha_de_datos|personal_data", n):
        return "datos"
    if re.search(r"cliente", n):
        return "clientes"
    if re.search(r"critic|p1\b|_p1|grave", n):
        return "critica"
    if re.search(r"alt[oa]|p2\b|_p2", n):
        return "alta"
    return None


def plazo_en_palabras(v) -> tuple:
    """(horas, días hábiles) de un plazo escrito: «dentro de las 2 horas», «en 5 días hábiles»."""
    t = str(v or "").lower()
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:horas?|hours?|h\b)", t)
    if m:
        return float(m[1].replace(",", ".")), None
    m = re.search(r"(\d+)\s*d[ií]as?\s*(?:h[áa]biles|[úu]teis|business)", t)
    return (None, int(m[1])) if m else (None, None)
CUANDO = {"todos": "todos", "todo": "todos", "siempre": "todos", "all": "todos",
          "critica": "critica", "criticos": "critica", "criticas": "critica", "solo_criticos": "critica",
          "alta_o_mas": "alta", "alta_o_superior": "alta", "critica_o_alta": "alta", "alta_y_critica": "alta",
          "datos_personales": "datos", "personales": "datos", "con_datos_personales": "datos",
          "clientes": "clientes", "clientes_afectados": "clientes", "afecta_clientes": "clientes"}
RESTAURACION = ("restauracion", "restore", "respaldo", "backup")


def revisar_ficha_amparo(f: dict) -> list[str]:
    p = []
    for i, x in enumerate(f.get("incidents") or []):
        for c in ("id", "severity", "detected_at", "source"):
            if x.get(c) in (None, ""):
                p.append(tx('incidents[{0}]: falta {1}', i, c))
        if x.get("severity") and SEV_SINONIMOS.get(norm(x["severity"])) not in SEVERIDADES:
            p.append(tx('incidents[{0}]: la severidad «{1}» no es crítica, alta, media ni baja', i, x['severity']))
        for c in ("detected_at", "contained_at"):
            if x.get(c) and not fecha_hora(x[c]):
                p.append(tx('incidents[{0}]: {1} «{2}» no es una fecha con hora', i, c, x[c]))
        for j, n in enumerate(x.get("notifications") or []):
            # Una constancia que no dice la hora va sin `at`: el motor dice que el plazo no se puede comprobar.
            for c in ("to", "source"):
                if n.get(c) in (None, ""):
                    p.append(tx('incidents[{0}].notifications[{1}]: falta {2}', i, j, c))
    for k, campos in (("reviews", ("incident", "date", "source")), ("tests", ("test", "date", "source"))):
        for i, x in enumerate(f.get(k) or []):
            for c in campos:
                if x.get(c) in (None, ""):
                    p.append(tx('{0}[{1}]: falta {2}', k, i, c))
    for i, q in enumerate(f.get("questions") or []):
        if not (q.get("question") and q.get("answer")):
            p.append(tx('questions[{0}]: lleva question y answer', i))
    return p


def aplica(cuando: str, inc: dict) -> bool:
    return (cuando == "todos" or (cuando == "critica" and inc["sev"] == "critica") or (cuando == "alta" and inc["sev"] in ("critica", "alta"))
            or (cuando == "datos" and inc["datos"]) or (cuando == "clientes" and inc["clientes"]))


def _palabras_prueba(v) -> set:
    return {w for w in norm(v).split("_") if len(w) > 2 and not w.isdigit() and w not in ("prueba", "informe", "del", "los", "las", "test", "plan")}


def programadas(docs: Path, cols: dict, no_proc: list, hechas: dict, hoy: dt.date, al: list) -> list:
    """Las pruebas con fecha programada de una tabla mixta: la que pasó su fecha sin un informe desde
    quince días antes de esa fecha está vencida. El informe se reconoce por las palabras de la prueba."""
    rutas = hallar(docs / "00-referencia", "matriz", "calendario")
    if not rutas:
        no_proc.append({"archivo": "00-referencia/", "motivo": tx('no está el calendario de continuidad')})
        return []
    t = Hoja(rutas[-1], ["prueba", "programada"], ["sistema", "responsable", "categoria"], ALIAS_CALENDARIO, cols.get("calendar"))
    if t.faltan:
        no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return []
    out = []
    for x in t.filas:
        if x.get("categoria") not in (None, "") and not norm(x["categoria"]).startswith(("continuidad", "prueba", "continuity", "recuperacion")):
            continue
        cuando = fecha(x["programada"])
        if not cuando:
            continue
        pal = _palabras_prueba(x["prueba"])
        restaura = bool(pal & {"restauracion", "restore", "respaldo", "respaldos", "backup", "backups"})
        lista = sorted((e for k, v in hechas.items() for e in v
                        if len(pal & _palabras_prueba(k)) >= min(2, len(pal)) and e["fecha"] >= cuando - dt.timedelta(days=15)),
                       key=lambda e: e["fecha"])
        hecha = lista[0] if lista else None
        out.append({"prueba": x["prueba"], "tipo": "restauración" if restaura else "continuidad", "sistema": x.get("sistema") or "",
                    "programada": iso(cuando), "ultima": iso(hecha["fecha"]) if hecha else None, "resultado": hecha["resultado"] if hecha else None,
                    "vence": iso(cuando)})
        if hecha or cuando >= hoy:
            continue
        k = norm(x["prueba"])
        al.append(alerta("restore_test_overdue" if restaura else "continuity_test_overdue",
                         tx('{0}: programada el {1} y sin informe de la prueba', x['prueba'], iso(cuando)), t.cita(x, docs),
                         responsable=x.get("responsable") or None, dias=(hoy - cuando).days, clave=f"prueba:{k}"))
    return out


def amparo(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _pais(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "amparo", periodo)
    problemas = revisar_ficha_amparo(ficha)
    excl = excluidos(docs, cfg)
    al: list[dict] = []
    no_proc: list[dict] = list(excl)
    cols = cfg.get("columns") or {}
    cont = plazos(cfg, "incident", "containment_hours")
    # La revisión posterior: un plazo para todo o uno por severidad, en días calendario o hábiles (CISO-20).
    _rd = (cfg.get("incident") or {}).get("review_days")
    rev_sev = plazos(cfg, "incident", "review_days") if isinstance(_rd, dict) else {}
    rev_dias = numero(_rd) if not isinstance(_rd, dict) else None
    rev_habiles = bool((cfg.get("incident") or {}).get("review_business_days"))
    feriados = set(cfg.get("holidays") or [])
    corte = fin_del_dia(hoy)
    citadas = {str(x.get("source")) for x in ficha.get("incidents") or []} | \
              {str(n.get("source")) for x in ficha.get("incidents") or [] for n in x.get("notifications") or []} | \
              {str(x.get("source")) for k in ("reviews", "tests", "reviewed") for x in ficha.get(k) or []} | \
              {str(x.get("first_evidence_source")) for x in ficha.get("incidents") or []} | \
              {str((x.get(k) or {}).get("source")) for x in ficha.get("incidents") or [] for k in ("extortion", "crisis_decision", "exfiltration_scope")}
    for carpeta, que in (("70-incidentes", tx('es parte de un incidente; corre resilience-scan')), ("80-revisiones", tx('es la revisión de un incidente; corre resilience-scan')),
                         ("90-continuidad", tx('es una prueba de continuidad o de restauración; corre resilience-scan'))):
        problemas += _sin_ficha(docs, carpeta, citadas, excl, que)

    # Los incidentes de la ficha, con su severidad canónica.
    incs = []
    for x in ficha.get("incidents") or []:
        det = fecha_hora(x.get("detected_at"))
        if not det:
            continue
        incs.append({"id": str(x.get("id")), "sev": SEV_SINONIMOS.get(norm(x.get("severity"))), "det": det, "cont": fecha_hora(x.get("contained_at")),
                     "cerrado": fecha(x.get("closed_on")), "datos": bool(x.get("personal_data")), "clientes": bool(x.get("customers_affected")),
                     "notifs": [{"a": n.get("to"), "cuando": fecha_hora(n.get("at")), "fuente": n.get("source")} for n in x.get("notifications") or []],
                     "fuente": x.get("source"), "titulo": x.get("title") or "",
                     "primera": fecha_hora(x.get("first_evidence_at")) or (dt.datetime.combine(fecha(x.get("first_evidence_at")), dt.time()) if fecha(x.get("first_evidence_at")) else None),
                     "primera_fuente": x.get("first_evidence_source"), "exfiltracion": bool(x.get("data_exfiltrated")), "alcance": x.get("exfiltration_scope") or {},
                     "extorsion": x.get("extortion") or {}, "decision": x.get("crisis_decision") or {}, "restringidos": [str(s) for s in x.get("restricted_services") or []]})
    revisiones = {}
    for r in ficha.get("reviews") or []:
        d = fecha(r.get("date"))
        if d:
            revisiones.setdefault(str(r.get("incident")), []).append({"fecha": d, "fuente": r.get("source")})

    # 1 · La contención contra el plazo de su severidad, y 3 · la revisión posterior.
    linea = []
    for i in sorted(incs, key=lambda x: (x["det"], x["id"])):
        limite = cont.get(i["sev"])
        tomo = horas(i["det"], i["cont"]) if i["cont"] else None
        rv = sorted(revisiones.get(i["id"], []), key=lambda e: e["fecha"])
        linea.append({"id": i["id"], "titulo": i["titulo"], "severidad": i["sev"], "detectado": i["det"].isoformat(timespec="minutes"),
                      "contenido": i["cont"].isoformat(timespec="minutes") if i["cont"] else None, "horas": tomo, "plazo_horas": limite,
                      "cerrado": iso(i["cerrado"]), "revision": iso(rv[0]["fecha"]) if rv else None})
        cita = {"archivo": i["fuente"]}
        if limite is not None:
            if tomo is not None and tomo > limite:
                al.append(alerta("incident_response_late", tx('{0}{1}: {2}, contenido en {3:g} horas y la política da {4:g}', i['id'], ' · ' + i['titulo'] if i['titulo'] else '', i['sev'], tomo, limite),
                                 cita, dias=None, clave=f"contencion:{i['id']}"))
            elif tomo is None and horas(i["det"], corte) > limite:
                al.append(alerta("incident_response_late", tx('{0}{1}: {2}, detectado el {3} y sin contención registrada; la política da {4:g} horas', i['id'], ' · ' + i['titulo'] if i['titulo'] else '', i['sev'], i['det'].isoformat(timespec='minutes'), limite), cita, clave=f"contencion:{i['id']}"))
        rdias = rev_sev.get(i["sev"]) if rev_sev else rev_dias
        if i["cerrado"] and rdias is not None:
            tope = N.dia_habil(i["cerrado"], int(rdias), feriados) if rev_habiles else i["cerrado"] + dt.timedelta(days=int(rdias))
            unidad = tx('{0} días{1}', int(rdias), ' hábiles' if rev_habiles else '')
            if not rv and tope < hoy:
                al.append(alerta("incident_without_review", tx('{0}: cerrado el {1} y sin revisión posterior; la política da {2}', i['id'], iso(i['cerrado']), unidad),
                                 cita, dias=(hoy - tope).days, clave=f"revision:{i['id']}"))
            elif rv and rv[0]["fecha"] > tope:
                al.append(alerta("incident_without_review", tx('{0}: cerrado el {1} y revisado el {2}, fuera de los {3} de la política', i['id'], iso(i['cerrado']), iso(rv[0]['fecha']), unidad),
                                 [cita, {"archivo": rv[0]["fuente"]}], dias=(rv[0]["fecha"] - tope).days, clave=f"revision:{i['id']}"))

    # 2 · Las notificaciones de la matriz.
    notifs = []
    t = leer_tabla(docs, "00-referencia", ("matriz_notificaciones", "notificaciones", "matriz"), ["destinatario", "cuando"],
                   ["plazo_horas", "plazo_dias_habiles", "norma", "categoria", "severidad"], ALIAS_MATRIZ, cols.get("notifications"), no_proc, tx('la matriz de notificaciones'))
    reglas = []
    feriados = set(cfg.get("holidays") or [])
    for x in t.filas if t else []:
        if x.get("categoria") not in (None, "") and not norm(x["categoria"]).startswith(("notificacion", "notification")):
            continue
        c = cuando_de(x["cuando"]) or cuando_de(x.get("severidad"))
        h, dh = numero(x.get("plazo_horas")), numero(x.get("plazo_dias_habiles"))
        if h is None and dh is None:
            h, dh = plazo_en_palabras(x.get("plazo_horas"))
        if not c or (h is None and dh is None):
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('fila {0}: ', x['_fila']) + (
                tx('«{0}» no es todos, crítica, alta o más, datos personales ni clientes afectados', x['cuando']) if not c else
                tx('el plazo «{0}» no es un número de horas ni de días hábiles', str(x.get('plazo_horas') or x.get('plazo_dias_habiles') or '')[:60]))})
            continue
        # «Supervisor financiero + CSIRT nacional»: cada destinatario es su propia notificación. «OCC / Federal Banking
        # Regulator» es uno solo con dos nombres: la notificación a cualquiera de ellos la cumple.
        for d_ in [z.strip() for z in re.split(r"\s+\+\s+|\s*;\s*", str(x["destinatario"])) if z.strip()]:
            nombres = [z.strip() for z in re.split(r"\s+/\s+", d_) if z.strip()]
            reglas.append({"destinatario": d_, "nombres": nombres, "cuando": c, "horas": h, "dias_habiles": None if h is not None else int(dh),
                           "norma": x.get("norma") or "", "cita": t.cita(x, docs)})

    def plazo_de(r: dict) -> str:
        return tx('{0:g} horas', r['horas']) if r["horas"] is not None else tx('{0} días hábiles', r['dias_habiles'])
    for i in sorted(incs, key=lambda x: (x["det"], x["id"])):
        for r in reglas:
            if not aplica(r["cuando"], i):
                continue
            if r["horas"] is not None:
                tope = i["det"] + dt.timedelta(hours=r["horas"])
            else:                  # hasta el final del día hábil n después de la detección
                tope = dt.datetime.combine(N.dia_habil(i["det"].date(), r["dias_habiles"], feriados), dt.time(23, 59))
            d = norm(r["destinatario"])
            # El destinatario por sus palabras completas: «ANP» (el regulador del petróleo) no es «ANPD» (el de los datos).
            def suya(n: dict) -> bool:
                na = set(norm(n["a"]).split("_"))
                return any((dp := set(norm(x).split("_"))) <= na or na <= dp for x in r.get("nombres") or [r["destinatario"]])
            es_suya = [n for n in i["notifs"] if suya(n)]
            hecha = sorted((n for n in es_suya if n["cuando"]), key=lambda n: n["cuando"])
            sin_hora = [n for n in es_suya if not n["cuando"]]
            n = hecha[0] if hecha else None
            notifs.append({"incidente": i["id"], "destinatario": r["destinatario"], "tope": tope.isoformat(timespec="minutes"),
                           "hecha": n["cuando"].isoformat(timespec="minutes") if n else None, "norma": r["norma"],
                           "a_tiempo": bool(n and n["cuando"] <= tope)})
            k = f"notificacion:{i['id']}:{d}"
            if n and n["cuando"] > tope:
                al.append(alerta("incident_notification_late", tx('{0} → {1}: notificado el {2}, {3:g} horas después del plazo de {4}{5}', i['id'], r['destinatario'], n['cuando'].isoformat(timespec='minutes'), horas(tope, n['cuando']), plazo_de(r), ' (' + r['norma'] + ')' if r['norma'] else ''),
                                 [r["cita"], {"archivo": n["fuente"]}], clave=k))
            elif not n and sin_hora and tope < corte:
                al.append(alerta("incident_notification_late", tx('{0} → {1}: hay constancia de la notificación pero no dice la hora; el plazo de {2}{3} no se puede comprobar', i['id'], r['destinatario'], plazo_de(r), ' (' + r['norma'] + ')' if r['norma'] else ''),
                                 [r["cita"], {"archivo": sin_hora[0]["fuente"]}], clave=k))
            elif not n and tope < corte:
                al.append(alerta("incident_notification_late", tx('{0} → {1}: la matriz pide notificar en {2}{3} y la ficha no registra la notificación', i['id'], r['destinatario'], plazo_de(r), ' (' + r['norma'] + ')' if r['norma'] else ''),
                                 [r["cita"], {"archivo": i["fuente"]}], clave=k))

    # 4 · Las pruebas de continuidad, de recuperación y de restauración.
    hechas: dict[str, list] = {}
    for x in ficha.get("tests") or []:
        d = fecha(x.get("date"))
        if d and d <= hoy:
            hechas.setdefault(norm(x.get("test")), []).append({"fecha": d, "fuente": x.get("source"), "resultado": x.get("result")})
    pruebas = []
    t = leer_tabla(docs, "00-referencia", ("calendario",), ["prueba", "tipo", "frecuencia_dias"], ["sistema", "responsable"], ALIAS_CALENDARIO,
                   cols.get("calendar"), [] if hallar(docs / "00-referencia", "matriz") else no_proc, tx('el calendario de continuidad'))
    if t is None:
        # El calendario dentro de la matriz, con la fecha programada de cada prueba (CISO-19).
        pruebas += programadas(docs, cols, no_proc, hechas, hoy, al)
    for x in t.filas if t else []:
        dias = dias_de(x["frecuencia_dias"])
        restaura = norm(x["tipo"]).startswith(RESTAURACION)
        k = norm(x["prueba"])
        lista = sorted(hechas.get(k, []), key=lambda e: e["fecha"])
        ultima = lista[-1] if lista else None
        vence = ultima["fecha"] + dt.timedelta(days=dias) if ultima and dias else None
        pruebas.append({"prueba": x["prueba"], "tipo": x["tipo"], "sistema": x.get("sistema") or "", "cada_dias": dias,
                        "ultima": iso(ultima["fecha"]) if ultima else None, "resultado": ultima["resultado"] if ultima else None, "vence": iso(vence)})
        if not dias or (ultima and vence >= hoy):
            continue
        detalle = (tx('{0}: ninguna prueba registrada; el calendario pide una cada {1} días', x['prueba'], dias) if not ultima else
                   tx('{0}: la última prueba es del {1}; tocaba el {2}', x['prueba'], iso(ultima['fecha']), iso(vence)))
        kw = {"cita": t.cita(x, docs) if not ultima else [t.cita(x, docs), {"archivo": ultima["fuente"]}],
              "responsable": x.get("responsable") or None, "dias": (hoy - vence).days if ultima else None, "clave": f"prueba:{k}"}
        al.append(alerta("restore_test_overdue", detalle, **kw) if restaura else alerta("continuity_test_overdue", detalle, **kw))

    # 5 · Detectar tarde y contener a propósito (breach-response).
    ic = cfg.get("incident") or {}
    dwell, scope_d, ext_d = int(ic.get("dwell_days", 30)), int(ic.get("scope_days", 10)), int(ic.get("extortion_alert_days", 7))
    con_plan = {norm(p_["sistema"]) for p_ in pruebas if p_.get("sistema")}
    crisis = []
    for i in sorted(incs, key=lambda x: (x["det"], x["id"])):
        cita = {"archivo": i["fuente"]}
        fila = {"id": i["id"], "titulo": i["titulo"], "permanencia": None, "exfiltracion": i["exfiltracion"], "alcance": None,
                "plazo_publicacion": None, "decision": None, "restringidos": []}
        if i["primera"]:
            dias_ = (i["det"] - i["primera"]).days
            fila["permanencia"] = dias_
            if dias_ > dwell:
                al.append(alerta("intrusion_dwell_over_threshold", tx('{0}: la primera evidencia de la intrusión es del {1} y se detectó el {2}, {3} días después; el umbral es de {4}', i['id'], iso(i['primera'].date()), iso(i['det'].date()), dias_, dwell),
                                 [cita] + ([{"archivo": i["primera_fuente"]}] if i["primera_fuente"] else []), dias=dias_ - dwell, clave=f"permanencia:{i['id']}"))
        if i["exfiltracion"]:
            cats, regs = i["alcance"].get("categories") or [], i["alcance"].get("records")
            fila["alcance"] = {"categorias": cats, "registros": regs}
            pasados = (hoy - i["det"].date()).days
            if not (cats and regs not in (None, "")) and pasados > scope_d:
                al.append(alerta("exfiltration_scope_undetermined", tx('{0}: robo de datos detectado el {1} y, {2} días después, sin las categorías y el volumen de lo extraído', i['id'], iso(i['det'].date()), pasados),
                                 cita, dias=pasados - scope_d, clave=f"alcance:{i['id']}"))
        tope = fecha(i["extorsion"].get("deadline"))
        if tope:
            dec = fecha(i["decision"].get("date"))
            fila["plazo_publicacion"], fila["decision"] = iso(tope), iso(dec)
            # Toda amenaza con fecha y sin decisión del comité es señal, falte lo que falte (decisión de José,
            # 16-dic-2026, por CISO-CA-01): la ventana de la política (`incident.extortion_alert_days`) solo
            # decide la urgencia. Fuera de ella la señal baja un escalón y dice cuántos días quedan.
            if not dec or dec > tope:
                faltan = (tope - hoy).days
                txt = (tx('{0}: amenaza de publicación con fecha del {1} y la decisión del comité de crisis es del {2}, después', i['id'], iso(tope), iso(dec)) if dec else
                       tx('{0}: amenaza de publicación con fecha del {1} y sin decisión registrada del comité de crisis', i['id'], iso(tope)))
                if faltan > ext_d:
                    txt += tx('; faltan {0} días y la política escala a {1} días del plazo', faltan, ext_d)
                al.append(alerta("extortion_deadline_without_decision", txt, [cita] + ([{"archivo": i["extorsion"]["source"]}] if i["extorsion"].get("source") else []),
                                 dias=(hoy - tope).days if tope < hoy else None, severidad=2 if faltan > ext_d else None,
                                 clave=f"extorsion:{i['id']}"))
        for s_ in i["restringidos"]:
            plan = norm(s_) in con_plan
            fila["restringidos"].append({"servicio": s_, "plan": plan})
            if not plan:
                al.append(alerta("containment_without_continuity_plan", tx('{0}: {1} se restringió para contener el incidente y no tiene plan de continuidad en el calendario', i['id'], s_),
                                 cita, clave=f"contencion_plan:{i['id']}:{norm(s_)}"))
        if fila["permanencia"] is not None or fila["exfiltracion"] or fila["plazo_publicacion"] or fila["restringidos"]:
            crisis.append(fila)

    rs_ = respaldos(cfg, hoy)
    al += rs_.pop("alertas")
    no_proc += rs_.pop("no_procesado")
    partes = {
        "backup-check": rs_,
        "resilience-scan": {"incidentes": len(incs), "revisiones": sum(len(v) for v in revisiones.values()), "pruebas": len(ficha.get("tests") or []),
                            "excluidos": excl, "fuentes": ["F-04"]},
        "incident-timeline": {"incidentes": linea, "plazos": {s: cont.get(s) for s in SEVERIDADES}, "revision_dias": rev_sev or rev_dias, "revision_habiles": rev_habiles, "fuentes": ["F-04"]},
        "notifications": {"notificaciones": notifs},
        "continuity-tests": {"pruebas": pruebas},
        "breach-check": {"incidentes": crisis, "umbral_permanencia": dwell},
    }
    vence = sorted(({"fecha": p["vence"], "que": tx('{0} · prueba', p['prueba']), "caso": p["prueba"], "estado": "pendiente", "comando": "continuity-tests"}
                    for p in pruebas if p["vence"] and 0 <= (fecha(p["vence"]) - hoy).days <= 30), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "amparo", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas,
            "preguntas": ficha.get("questions") or [], "vence": vence}


def _pais(cfg: dict) -> None:
    N._PAIS[0] = N.pais_de(cfg)


# ================================================================ el reporte

NOMBRE = {"alexis": "Alexis", "guillermo": "Guillermo", "amparo": "Amparo"}
SENALES_DE = {
    "soa-status": {"soa_control_unassigned"},
    "control-evidence": {"control_without_evidence", "control_evidence_stale"},
    "access-reviews": {"access_review_overdue", "access_change_not_executed"},
    "third-parties": {"third_party_assessment_overdue"},
    "risk-register": {"risk_acceptance_expired"},
    "vuln-sla": {"vuln_past_sla", "vuln_exception_expired"},
    "kev-check": {"kev_past_due"},
    "unpatchable-check": {"asset_end_of_life", "kev_mitigated_without_evidence"},
    "scan-coverage": {"asset_not_scanned", "vuln_closed_without_rescan", "asset_not_in_inventory"},
    "incident-timeline": {"incident_response_late", "incident_without_review"},
    "notifications": {"incident_notification_late"},
    "continuity-tests": {"continuity_test_overdue", "restore_test_overdue"},
    "breach-check": {"intrusion_dwell_over_threshold", "exfiltration_scope_undetermined", "extortion_deadline_without_decision", "containment_without_continuity_plan"},
    "pentest-check": {"pentest_finding_past_sla", "pentest_closed_without_retest"},
    "exceptions-check": {"exception_expired", "exception_without_approval", "exception_without_owner"},
    "identity-check": {"guest_account_inactive", "guest_account_unowned", "payment_sod_conflict", "vendor_remote_access_uncontrolled", "ai_agent_without_controls"},
    "backup-check": {"backup_gap_over_rpo"},
}


def reporte(r: dict, comando: str, version: str) -> str:
    return marco_reporte(r, comando, version, agente=NOMBRE.get(r.get("agente"), r.get("agente")), senales=SENALES_DE.get(comando),
                         alcance=tx('periodo {0}', r['periodo']), cuerpo=_cuerpo, familia="criterio-ciso")


def _si(b) -> str:
    return "sí" if b else "no"


def _cuerpo(r: dict, comando: str, p: dict | None) -> list[str]:
    l: list[str] = []
    if comando == "breach-check" and p:
        if not p["incidentes"]:
            return l + [tx('Ningún incidente de la ficha trae permanencia, robo de datos, amenaza de publicación ni servicios restringidos.'), ""]
        l += [tx('| Incidente | Días adentro | Robo de datos y su alcance | Plazo de publicación | Decisión del comité | Servicios restringidos |'), "|---|---|---|---|---|---|"]
        for x in p["incidentes"]:
            al_ = x["alcance"]
            robo = ("—" if not x["exfiltracion"] else
                    (tx('sí: {0}; {1} registros', ', '.join(al_['categorias']), al_['registros']) if al_ and al_["categorias"] and al_["registros"] not in (None, "") else tx('sí, alcance sin determinar')))
            rs = ", ".join(f"{s['servicio']}{'' if s['plan'] else ' ' + tx('(sin plan)')}" for s in x["restringidos"]) or "—"
            l.append(f"| {x['id']} | {x['permanencia'] if x['permanencia'] is not None else '—'} | {robo} | {x['plazo_publicacion'] or '—'} | {x['decision'] or '—'} | {rs} |")
        return l + [""]
    if comando == "unpatchable-check" and p:
        if p["fin_soporte"]:
            l += [tx('| Activo | Producto | Versión | Fin de soporte | Fuente |'), "|---|---|---|---|---|"]
            l += [f"| {x['activo']} | {x['producto']} | {x['version'] or '—'} | {x['fin']} | {x['fuente']} |" for x in p["fin_soporte"]]
            l.append("")
        elif p["sin_referencia"]:
            l += [tx('Sin la tabla de fin de soporte en `00-referencia/`: los productos del inventario no se comparan.'), ""]
        if p["mitigaciones"]:
            l += [tx('| Activo | Vulnerabilidad | En el catálogo KEV | Evidencia de la mitigación |'), "|---|---|---|---|"]
            l += [f"| {x['activo']} | {x['vulnerabilidad']} | {tv('sí') if x['kev'] else tv('no')} | {x['evidencia'] or '—'} |" for x in p["mitigaciones"]]
            l.append("")
        return l
    if comando == "identity-check" and p:
        if p["invitados"]:
            l += [tx('| Invitado | Último inicio de sesión | Patrocinador | Vence |'), "|---|---|---|---|"]
            l += [f"| {x['cuenta']} | {x['ultimo'] or '—'} | {x['patrocinador'] or '—'} | {x['vence'] or '—'} |" for x in p["invitados"]]
            l.append("")
        if p["conflictos"]:
            l += [tx('| Identidad | Sistema | Inicia y aprueba pagos |'), "|---|---|---|"]
            l += [f"| {x['identidad']} | {x['sistema']} | {tv('sí')} |" for x in p["conflictos"]]
            l.append("")
        if p.get("remotos"):
            l += [tx('| Tercero | Sistema | Tipo | Aprobado por | Vence |'), "|---|---|---|---|---|"]
            l += [f"| {x['tercero']} | {x['sistema']} | {x['tipo'] or '—'} | {x['aprobado_por'] or '—'} | {x['vence'] or '—'} |" for x in p["remotos"]]
            l.append("")
        if p.get("agentes"):
            l += [tx('| Agente de IA | Dueño | Identidad | Permisos | Registro de actividad |'), "|---|---|---|---|---|"]
            l += [f"| {x['agente']} | {x['dueno'] or '—'} | {x['identidad'] or '—'} | {x['permisos'] or '—'} | {tv('sí') if x['registro'] else tv('no')} |" for x in p["agentes"]]
            l.append("")
        if p["sin"]:
            l += [tx('Sin {0} en `20-accesos/`: eso no se compara.', ', '.join(tv(s) for s in p['sin'])), ""]
        return l
    if comando == "exceptions-check" and p:
        if p["excepciones"]:
            l += [tx('| Excepción | Control | Responsable | Aprobada por | Vence | Estado | Control compensatorio |'), "|---|---|---|---|---|---|---|"]
            l += [f"| {x['excepcion']} | {x['control']} | {x['responsable'] or '—'} | {x['aprobada_por'] or '—'} | {x['vence'] or '—'} | {tv(x['estado'])} | {x['compensatorio'] or '—'} |"
                  for x in p["excepciones"]]
            return l + [""]
        return l + [tx('No hay excepciones a los controles en `10-controles/`.'), ""]
    if comando == "pentest-check" and p:
        if p["hallazgos"]:
            l += [tx('| Hallazgo | Prueba | Severidad | Informe | Estado | Vence | Retest |'), "|---|---|---|---|---|---|---|"]
            l += [f"| {x['hallazgo']} | {x['prueba'] or '—'} | {tv(x['severidad'])} | {x['informe'] or '—'} | {tv(x['estado'])} | {x['vence'] or '—'} | {x['retest'] or '—'} |" for x in p["hallazgos"]]
            return l + [""]
        return l + [tx('No hay hallazgos de pruebas de penetración en `60-remediacion/`.'), ""]
    if comando == "backup-check" and p:
        if p["sistemas"]:
            l += [tx('| Sistema | RPO (horas) | Respaldos exitosos | Mayor brecha (horas) |'), "|---|---|---|---|"]
            l += [f"| {x['sistema']} | {x['rpo_horas']:g} | {x['respaldos_exitosos']} | {x['mayor_brecha_horas'] if x['mayor_brecha_horas'] is not None else '—'} |" for x in p["sistemas"]]
            return l + [""]
        return l + [tx('No están el análisis de impacto y la bitácora de respaldos en `90-continuidad/`.'), ""]
    if not p:
        return l
    excl = p.get("excluidos") or []
    if comando == "security-scan":
        l += [tx('**En la ficha:** {0} evidencias de controles, {1} revisiones de acceso y {2} evaluaciones de terceros.', p['evidencia'], p['revisiones'], p['evaluaciones']), ""]
    elif comando == "soa-status":
        l += [tx('| Control | Nombre | Aplicable | Estado | Responsable | Periodicidad |'), "|---|---|---|---|---|---|"]
        l += [f"| {c['control']} | {c['nombre']} | {_si(c['aplicable'])} | {c['estado'] or '—'} | {c['responsable'] or '—'} | "
              f"{str(c['periodicidad_dias']) + ' días' if c['periodicidad_dias'] else '—'} |" for c in p["controles"]]
        l += ["", tx('La declaración la aprueba una persona: aquí se dice qué control aplicable no tiene responsable.'), ""]
    elif comando == "control-evidence":
        l += [tx('| Control | Estado | Evidencias | La más reciente | Vence |'), "|---|---|---|---|---|"]
        l += [f"| {c['control']} · {c['nombre']} | {c['estado'] or '—'} | {c['evidencias']} | {c['ultima'] or '—'} | {c['vence'] or '—'} |" for c in p["controles"]]
        l += ["", tx('Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.'), ""]
    elif comando == "access-reviews":
        l += [tx('| Sistema | Cada | Última revisión | Tocaba | Responsable |'), "|---|---|---|---|---|"]
        l += [tx('| {0} | {1} días | {2} | {3} | {4} |', s['sistema'], s['cada_dias'] or '—', s['ultima'] or '—', s['vence'] or '—', s['responsable'] or '—') for s in p["sistemas"]]
        l.append("")
        if p.get("cambios"):
            l += [tx('| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |'), "|---|---|---|---|---|"]
            l += [f"| {c['sistema']} | {c['usuario']} | {tv(c['decision'])} | {c['revision'] or '—'} | {c['estado'] or '—'} |" for c in p["cambios"]]
            l.append("")
    elif comando == "third-parties":
        l += [tx('| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |'), "|---|---|---|---|---|---|---|"]
        l += [tx('| {0} | {1} | {2} | {3} días | {4} | {5} | {6} |', t['tercero'], t['servicio'] or '—', _si(t['critico']), t['cada_dias'] or '—', t['ultima'] or '—', t['resultado'] or '—', t['vence'] or '—')
              for t in p["terceros"]]
        l.append("")
    elif comando == "risk-register":
        l += [tx('| Riesgo | Decisión | Aceptado por | Revisión |'), "|---|---|---|---|"]
        l += [f"| {x['riesgo']} · {x['descripcion']} | {tv(x['decision'])} | {x['aceptado_por'] or '—'} | {x['revision'] or '—'} |" for x in p["riesgos"]]
        l += ["", tx('Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.'), ""]
    elif comando == "vuln-scan":
        l += [tx('| Escaneo | Fecha | Activos | Hallazgos |'), "|---|---|---|---|"]
        l += [f"| `{e['archivo']}` | {e['fecha']} | {e['activos']} | {e['hallazgos']} |" for e in p["escaneos"]]
        l += ["", tx('**Abiertas en el último escaneo de cada activo:** {0} · **Catálogo KEV:** {1}.', p['abiertas'], '`' + p['kev']['archivo'] + '`, ' + str(p['kev']['entradas']) + ' entradas' if p['kev']['archivo'] else tx('no está')), ""]
    elif comando == "vuln-sla":
        pl = p["plazos"]
        l += [tx('**Plazos de la política:** ') + " · ".join(tx('{0} {1} días', s, int(pl[s]) if pl[s] is not None else '—') for s in SEVERIDADES), "",
              tx('| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |'), "|---|---|---|---|---|---|---|"]
        l += [f"| {x['activo']} | {x['vulnerabilidad']}{' · ' + x['titulo'] if x['titulo'] else ''} | {tv(x['severidad'])} | {x['desde']} | {x['dias']} | "
              f"{int(x['plazo']) if x['plazo'] is not None else '—'} | {x['excepcion'] or '—'} |" for x in p["abiertas"]]
        l.append("")
    elif comando == "kev-check":
        l += [tx('**Catálogo KEV:** {0}.', '`' + p['kev']['archivo'] + '`, ' + str(p['kev']['entradas']) + ' entradas' if p['kev']['archivo'] else tx('no está')), "",
              tx('| Activo | Vulnerabilidad | Severidad | Abierta desde | Corrección del catálogo |'), "|---|---|---|---|---|"]
        l += [f"| {x['activo']} | {', '.join(x['kev'])} | {tv(x['severidad'])} | {x['desde']} | {x['kev_vence'] or '—'} |" for x in p["en_kev"]]
        l += ["", tx('La fecha de corrección es la que trae el catálogo de CISA (F-06); la directiva que la fija obliga a las agencias federales de los Estados Unidos, y el plazo de la organización es el de su política.'), ""]
    elif comando == "scan-coverage":
        l += [tx('**Ventana:** {0} días.', p['ventana']), "", tx('| Activo | Criticidad | Último escaneo | En la ventana |'), "|---|---|---|---|"]
        l += [f"| {a['activo']} | {a['criticidad'] or '—'} | {a['ultimo_escaneo'] or '—'} | {_si(a['en_ventana'])} |" for a in p["activos"]]
        if p["fuera_de_inventario"]:
            l += ["", tx('**Escaneados y fuera del inventario:** ') + ", ".join(p["fuera_de_inventario"]) + "."]
        l += ["", tx('| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |'), "|---|---|---|---|---|---|"]
        l += [f"| {c['ticket'] or '—'} | {c['activo']} | {c['vulnerabilidad']} | {c['cerrada']} | {c['escaneo_posterior'] or '—'} | {c['sigue'] or 'no'} |" for c in p["cierres"]]
        l.append("")
    elif comando == "resilience-scan":
        l += [tx('**En la ficha:** {0} incidentes, {1} revisiones posteriores y {2} pruebas.', p['incidentes'], p['revisiones'], p['pruebas']), ""]
    elif comando == "incident-timeline":
        pl = p["plazos"]
        l += [tx('**Plazos de contención de la política:** ') + " · ".join(f"{s} {pl[s]:g} h" if pl[s] is not None else f"{s} —" for s in SEVERIDADES)
              + ((tx(' · **Revisión posterior:** ') + (", ".join(f"{k} {int(v)}" for k, v in p["revision_dias"].items()) if isinstance(p["revision_dias"], dict)
                                                    else str(int(p["revision_dias"]))) + tx(' días{0}', ' hábiles' if p.get('revision_habiles') else ''))
                 if p["revision_dias"] not in (None, {}) else ""), "",
              tx('| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |'), "|---|---|---|---|---|---|---|---|"]
        l += [f"| {i['id']}{' · ' + i['titulo'] if i['titulo'] else ''} | {tv(i['severidad'])} | {i['detectado']} | {i['contenido'] or '—'} | "
              f"{_m(i['horas']) if i['horas'] is not None else '—'} | {_m(i['plazo_horas']) if i['plazo_horas'] is not None else '—'} | {i['cerrado'] or '—'} | {i['revision'] or '—'} |"
              for i in p["incidentes"]]
        l.append("")
    elif comando == "notifications":
        l += [tx('| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |'), "|---|---|---|---|---|---|"]
        l += [f"| {n['incidente']} | {n['destinatario']} | {n['norma'] or '—'} | {n['tope']} | {n['hecha'] or '—'} | {_si(n['a_tiempo'])} |" for n in p["notificaciones"]]
        l += ["", tx('La matriz es de la organización: los destinatarios y los plazos que exige cada norma los fija ella. Ninguna notificación la hace el agente.'), ""]
    elif comando == "continuity-tests":
        l += [tx('| Prueba | Tipo | Sistema | Cada | Última | Resultado | Tocaba |'), "|---|---|---|---|---|---|---|"]
        l += [tx('| {0} | {1} | {2} | {3} días | {4} | {5} | {6} |', x['prueba'], x['tipo'], x['sistema'] or '—', x['cada_dias'] or '—', x['ultima'] or '—', x['resultado'] or '—', x['vence'] or '—')
              for x in p["pruebas"]]
        l.append("")
    if excl:
        l += [tx('**Excluidos por omisión:** {0} archivos —credenciales, llaves o respaldos— que el motor no abre: ', len(excl)) + ", ".join(f"`{x['archivo']}`" for x in excl) + ".", ""]
    if comando in ("vuln-scan", "vuln-sla", "kev-check", "scan-coverage"):
        l += [(tx('Se publica en Rostrum porque la configuración lo dice.') if p.get("publicar") else
               tx('No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).')), ""]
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
    nueva = lambda carpeta, desde: [p for p in (docs / carpeta).rglob("*") if p.is_file() and (not desde or dt.date.fromtimestamp(p.stat().st_mtime) >= desde)] if (docs / carpeta).is_dir() else []  # noqa: E731
    scan = {"alexis": "security-scan", "guillermo": "vuln-scan", "amparo": "resilience-scan"}[rol]
    carpetas = {"alexis": ("10-controles", "20-accesos", "30-terceros", "40-riesgos"), "guillermo": ("50-escaneos", "60-remediacion"),
                "amparo": ("70-incidentes", "80-revisiones", "90-continuidad")}[rol]
    u = ultima(scan)
    if not u or (hoy - u).days >= 7 or any(nueva(c, u) for c in carpetas) or nueva("00-referencia", u):
        toca.append(scan)
        motivo.append(tx('documentos nuevos o la revisión semanal'))
    r = {"alexis": alexis, "guillermo": guillermo, "amparo": amparo}[rol](cfg, periodo, hoy)
    for cmd, senales in SENALES_DE.items():
        if cmd in r["partes"] and any(a["signal"] in senales for a in r["alertas"]) and ultima(cmd) != hoy:
            toca.append(cmd)
            motivo.append(tx('{0} señales abiertas en {1}', sum(1 for a in r['alertas'] if a['signal'] in senales), N.nombre_comando(cmd).lower()))
    return {"toca": toca, "motivo": motivo, "hoy": iso(hoy), "callado": not toca}


# ================================================================ la línea de comandos

def _rol() -> str:
    return {"criterio-vulnerability": "guillermo", "criterio-resilience": "amparo"}.get(N.plugin(AQUI)["name"], "alexis")


def calcular(cfg: dict, rol: str, a) -> tuple[dict, Path]:
    hoy = _hoy(a)
    periodo = a.period or cfg.get("period")
    if not periodo:
        raise SystemExit(tx('falta el periodo: --period AAAA-MM o `period` en la configuración'))
    r = {"alexis": alexis, "guillermo": guillermo, "amparo": amparo}[rol](cfg, periodo, hoy)
    destino = cfg["_estado"] / SUB[rol] / periodo / "resultados.json"
    escribir_json(destino, r)
    return r, destino


def main() -> int:
    ap = N.argumentos(tx('El motor de Alexis, Guillermo y Amparo.'))
    ap.add_argument("action", choices=["init", "config", "terminos", "aceptar", "inventario", "convertir", "excluidos", "escaneo",
                                       "compute", "reporte", "despertar", "responder", "corrida", "buscar-raiz", "marcar-raiz", "arranque", "dejar-listo", "selftest"])
    a = ap.parse_args()
    if a.action == "selftest":
        return selftest()
    if a.action == "excluidos":
        docs = a.docs
        cfg = {}
        if a.config:
            cfg, _ = N.cargar_config(a.config)
            docs = docs or cfg["_docs"]
        if not docs:
            ap.error("--docs o --config")
        print(json.dumps(excluidos(docs, cfg), ensure_ascii=False, indent=2))
        return 0
    if a.action == "escaneo":
        if not a.file:
            ap.error("--file es la exportación del escáner")
        cfg = {}
        if a.config:
            cfg, _ = N.cargar_config(a.config)
        t = Hoja(a.file, ["activo", "vulnerabilidad"], ["titulo", "severidad", "cvss", "primera", "fecha"], ALIAS_ESCANER,
                 (cfg.get("scanner") or {}).get("columns"))
        sin_sev = sum(1 for x in t.filas if severidad(x.get("severidad"), x.get("cvss")) is None)
        salida = {"columnas": {k: t.cabecera[i] for k, i in t.mapa.items()} if t.mapa else {}, "faltan": t.faltan, "filas": len(t.filas),
                  "sin_severidad": sin_sev, "fecha_en_el_nombre": bool(FECHA_EN_NOMBRE.search(a.file.name))}
        if t.faltan:
            salida["pregunta"] = (tx('La exportación no trae una columna reconocible para {0}. Di cuál es, con su cabecera tal cual, en scanner.columns; sin ella no se procesa.', ', '.join(t.faltan)))
        print(json.dumps(salida, ensure_ascii=False, indent=2))
        return 0 if not t.faltan else 1
    return N.despachar(a, ap, aqui=AQUI, rol=_rol(), estructura_json=ESTRUCTURA, subcarpetas=tuple(SUB.values()),
                       revisar_config=revisar_config, calcular=calcular, reporte=reporte, despertar=despertar,
                       excluir=lambda docs, cfg: [x["archivo"] for x in excluidos(docs, cfg)])


# ================================================================ la prueba del motor

def selftest() -> int:
    fallas = []

    def ok(nombre, obtenido, esperado):
        if obtenido == esperado:
            print(f"  ok  {nombre}")
        else:
            fallas.append(nombre)
            print(f"  FALLA  {nombre}: {obtenido!r} en lugar de {esperado!r}")

    hoy = dt.date(2026, 10, 15)
    ok("los países del registro pasan", [c for c in N.PAISES if N.revisar_pais({"country": c})], [])
    ok("la escala del CVSS (F-05)", [severidad_cvss(x) for x in (0.0, 0.1, 3.9, 4.0, 6.9, 7.0, 8.9, 9.0, 10.0)],
       ["ninguna", "baja", "baja", "media", "media", "alta", "alta", "critica", "critica"])
    ok("la severidad dicha manda sobre el puntaje", severidad("High", "9.8"), "alta")
    # Encabezados de exportación de uso común, en inglés, con el estado «Remediated» como corregido.
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / "hallazgos.csv"
        f.write_text("Asset IP Address,Asset Hostname,Vulnerability CVE IDs,Vulnerability Title,Vulnerability CVSS Score,"
                     "Date First Discovered,Date Most Recently Discovered,Vulnerability Status\n"
                     "10.0.5.22,srv-01,CVE-2022-26809,RPC,9.8,2023-10-10,2023-10-25,Remediated\n", encoding="utf-8")
        h = Hoja(f, ["activo", "vulnerabilidad"], ["titulo", "severidad", "cvss", "primera", "fecha", "estado", "plugin"], ALIAS_ESCANER, {})
        ok("encabezados de uso común: activo, CVE, fechas y estado", (h.faltan, h.filas[0]["activo"], h.filas[0]["vulnerabilidad"],
           h.filas[0]["primera"], h.filas[0]["fecha"], norm(h.filas[0]["estado"]) in FIJADO), ([], "10.0.5.22", "CVE-2022-26809", "2023-10-10", "2023-10-25", True))
    ok("sin severidad, la del puntaje", severidad("", "9.8"), "critica")
    ok("informativa no es una vulnerabilidad", severidad("None", None), "ninguna")
    ok("el mismo control escrito de tres formas", {control_id("A.8.13"), control_id("8.13"), control_id("A 8.13 Respaldo")}, {"8.13"})
    ok("una periodicidad en palabras o en días", [dias_de("trimestral"), dias_de("90"), dias_de("cada 30 días"), dias_de("")], [92, 90, 30, None])
    with tempfile.TemporaryDirectory() as t_:
        (Path(t_) / "4.4_sistemas_y_terceros_2026-09-30.csv").write_text("tipo_entidad,id_registro\n", encoding="utf-8")
        ok("el número del ítem del requerimiento no es parte del nombre", [p.name for p in hallar(Path(t_), "sistemas")], ["4.4_sistemas_y_terceros_2026-09-30.csv"])
    ok("una fecha con hora", fecha_hora("2026-09-14T10:30"), dt.datetime(2026, 9, 14, 10, 30))
    ok("una fecha con hora, día primero", fecha_hora("14/09/2026 10:30"), dt.datetime(2026, 9, 14, 10, 30))
    ok("los CVE de una celda", cves("CVE-2024-3400, cve-2023-4966"), ["CVE-2023-4966", "CVE-2024-3400"])
    ok("Guillermo sin los plazos de la política: la configuración no pasa",
       any("vulnerability.sla_days" in x for x in revisar_config({"entity": {"id": "1", "name": "x", "country": "CO"}, "period": "2026-10"}, "guillermo")), True)
    ok("Amparo sin los plazos de contención: la configuración no pasa",
       any("incident.containment_hours" in x for x in revisar_config({"entity": {"id": "1", "name": "x", "country": "CO"}, "period": "2026-10"}, "amparo")), True)
    # Los formatos de los fabricantes (F-08, F-09).
    with tempfile.TemporaryDirectory() as tmp:
        import gzip
        d = Path(tmp) / "docs"
        (d / "50-escaneos").mkdir(parents=True)
        (d / "50-escaneos" / "tenable-2026-10-01.csv").write_text(
            "asset.name,asset.display_ipv4_address,definition.id,definition.name,definition.cve,severity,definition.cvss4.base_score,first_observed,last_seen,state\n"
            "web-01,10.0.0.1,1001,Falla A,CVE-2099-0001,high,8.1,2026-08-01T10:00:00Z,2026-10-01T10:00:00Z,Active\n"
            "db-01,10.0.0.2,1002,Falla B,CVE-2099-0002,critical,9.8,2026-07-01T10:00:00Z,2026-10-01T10:00:00Z,Fixed\n", encoding="utf-8")
        with gzip.open(d / "50-escaneos" / "defender-2026-10-02.json.gz", "wt", encoding="utf-8") as fh:
            fh.write(json.dumps({"DeviceId": "a1", "DeviceName": "app-01", "CveId": "CVE-2099-0003", "VulnerabilitySeverityLevel": "Critical",
                                 "CvssScore": 9.8, "FirstSeenTimestamp": "2026-09-01T00:00:00Z", "LastSeenTimestamp": "2026-10-02T00:00:00Z",
                                 "SoftwareName": "servidor", "SoftwareVendor": "sintetico", "SoftwareVersion": "1.0"}) + "\n")
        np_: list = []
        es = escaneos(d, {}, np_, [])
        ok("Tenable (F-08): se reconoce por sus columnas, y el hallazgo «fixed» no está abierto pero el activo sí se escaneó",
           [(e["formato"], e["fuente"], e["cubre"], [x["vuln"] for x in e["filas"]], sorted(e["activos"])) for e in es if e["fuente"] == "F-08"],
           [("Tenable Vulnerability Management", "F-08", True, ["CVE-2099-0001"], ["db_01", "web_01"])])
        ok("Defender (F-09): el JSON comprimido, con su severidad y su primera detección; no dice qué equipos se escanearon",
           [(e["formato"], e["cubre"], [(x["a"], x["vuln"], x["sev"], x["primera"]) for x in e["filas"]]) for e in es if e["fuente"] == "F-09"],
           [("Microsoft Defender Vulnerability Management", False, [("app_01", "CVE-2099-0003", "critica", dt.date(2026, 9, 1))])])
        ok("sin filas que no se pudieron procesar", np_, [])
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "seguridad" / "e1", t / "estado" / "e1"
        ref = docs / "00-referencia"
        # Lo que nunca se procesa.
        (docs / "10-controles").mkdir(parents=True)
        (docs / "10-controles" / "servidor.pem").write_text("-----BEGIN", encoding="utf-8")
        (docs / "10-controles" / "credenciales-vpn.txt").write_text("x", encoding="utf-8")
        (docs / "10-controles" / "A.8.13_respaldo_2026-09.pdf").write_text("respaldo", encoding="utf-8")
        (docs / "10-controles" / "A.5.15_control-acceso_2026-03.pdf").write_text("acceso", encoding="utf-8")
        ok("las llaves y las credenciales se excluyen por omisión", [x["archivo"] for x in excluidos(docs, {})],
           ["10-controles/credenciales-vpn.txt", "10-controles/servidor.pem"])
        sys.path.insert(0, str(AQUI))
        import texto
        cache = Path(t) / "cache-convertir"
        man = texto.convertir(docs, cache, "10-controles", {x["archivo"] for x in excluidos(docs, {})})
        ok("convertir no deja copia de una credencial ni de una llave (CISO-4)",
           (sorted(p.name for p in cache.rglob("*.md") if p.name.startswith(("credenciales", "servidor"))),
            sorted(f["path"] for f in man["files"] if f.get("reason") == "excluido: no se abre")),
           ([], ["10-controles/credenciales-vpn.txt", "10-controles/servidor.pem"]))
        ref.mkdir(parents=True)
        _xlsx(ref / "declaracion-aplicabilidad.xlsx", [["Control", "Nombre", "Aplicable", "Estado", "Responsable", "Periodicidad"],
                                                      ["A.5.15", "Control de acceso", "Sí", "Implementado", "Ana", "trimestral"],
                                                      ["A.8.13", "Respaldo de la información", "Sí", "Implementado", "Luis", "mensual"],
                                                      ["A.8.16", "Actividades de monitoreo", "Sí", "Implementado", "", "mensual"],
                                                      ["A.7.4", "Monitoreo de la seguridad física", "No", "", "", ""]])
        _csv(ref / "sistemas.csv", [["sistema", "revision_dias", "responsable"], ["Core bancario", "90", "Ana"], ["Correo", "180", "Luis"]])
        _csv(ref / "terceros.csv", [["tercero", "servicio", "critico", "evaluacion_dias"], ["Nube Uno", "hosting", "sí", "365"], ["Papelería", "insumos", "no", "365"],
                                    ["Pagos Dos", "pasarela", "sí", "365"]])
        _csv(docs / "40-riesgos" / "registro-riesgos.csv", [["riesgo", "descripcion", "decision", "aceptado_por", "revision"],
                                                             ["R-01", "Sistema heredado sin soporte", "Aceptar", "Gerente general", "2026-09-30"],
                                                             ["R-02", "Sin doble factor en el correo", "Mitigar", "", "2026-12-31"]])
        escribir_json(est / "seguridad" / "2026-10" / "ficha.json", {
            "evidence": [{"control": "A.8.13", "date": "2026-09-30", "source": "10-controles/A.8.13_respaldo_2026-09.pdf"},
                         {"control": "A.5.15", "date": "2026-03-31", "source": "10-controles/A.5.15_control-acceso_2026-03.pdf"}],
            "access_reviews": [{"system": "Core bancario", "date": "2026-05-10", "reviewer": "Ana", "source": "20-accesos/revision-accesos_core_2026-05-10.pdf"}],
            "third_party_assessments": [{"third_party": "Nube Uno", "date": "2025-12-01", "result": "sin hallazgos", "source": "30-terceros/evaluacion_nube-uno_2025-12-01.pdf"}]})
        cfg = {"entity": {"id": "900000000", "name": "Prueba", "country": "CO"}, "period": "2026-10", "_docs": docs, "_estado": est}
        r = alexis(cfg, "2026-10", hoy)
        ok("Alexis: sin evidencia, evidencia vencida, sin responsable, revisión de accesos, tercero y riesgo",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("access_review_overdue", "accesos:core_bancario"), ("access_review_overdue", "accesos:correo"),
            ("control_evidence_stale", "vigencia:5.15"), ("control_without_evidence", "evidencia:8.16"),
            ("risk_acceptance_expired", "riesgo:r_01"), ("soa_control_unassigned", "responsable:8.16"),
            ("third_party_assessment_overdue", "tercero:pagos_dos")])
        ok("Alexis: la ficha está completa y cita lo que hay", r["record_issues"], [])
        # Una sola tabla de sistemas y terceros, con su tipo y la criticidad por niveles (CISO-17): lo mismo.
        antes_ = sorted((a["signal"], a["key"]) for a in r["alertas"])
        orig = {f: f.read_text(encoding="utf-8") for f in (ref / "sistemas.csv", ref / "terceros.csv")}
        for f in orig:
            f.unlink()
        _csv(ref / "sistemas-y-terceros.csv", [["Inventario de sistemas y terceros"], [], ["Tipo", "Código", "Criticidad", "Frecuencia Revisión / Evaluación"],
                                              ["Sistema", "Core bancario", "Crítico", "90"], ["Sistema", "Correo", "Medio", "180"],
                                              ["Tercero", "Nube Uno", "Crítico", "Anual"], ["Tercero", "Papelería", "Bajo", "Anual"], ["Tercero", "Pagos Dos", "Alto", "365"]])
        ok("Alexis: sistemas y terceros en una sola tabla dan lo mismo (CISO-17)",
           sorted((a["signal"], a["key"]) for a in alexis(cfg, "2026-10", hoy)["alertas"]), antes_)
        (ref / "sistemas-y-terceros.csv").unlink()
        for f, txt in orig.items():
            f.write_text(txt, encoding="utf-8")
        ok("Alexis: lo excluido queda en lo no procesado", sum(1 for x in r["no_procesado"] if x["motivo"].startswith("excluido")), 2)
        md = reporte(r, "control-evidence", "0.0.0")
        ok("el reporte sigue el orden común", [x for x in md.splitlines() if x.startswith("## ")],
           ["## Lo que hay que atender", "## El resultado", "## Lo que no se pudo procesar", "## Las preguntas que hizo", "## Fuentes"])
        # Guillermo.
        (docs / "50-escaneos").mkdir(parents=True)
        cab = ["Host", "Plugin ID", "CVE", "Name", "Risk", "CVSS v4.0 Base Score", "First Found"]
        _csv(docs / "50-escaneos" / "escaneo-2026-08-20.csv", [cab,
             ["srv-01", "1001", "CVE-2024-3400", "Firewall RCE", "Critical", "10.0", "2026-08-20"],
             ["srv-01", "1002", "CVE-2023-1111", "TLS débil", "Medium", "5.3", "2026-08-20"],
             ["srv-02", "19506", "", "Información del escaneo", "None", "", ""],
             ["srv-03", "1003", "CVE-2022-2222", "Librería vieja", "", "7.5", "2026-06-01"]])
        _csv(docs / "50-escaneos" / "escaneo-2026-10-10.csv", [cab,
             ["srv-01", "1001", "CVE-2024-3400", "Firewall RCE", "Critical", "10.0", "2026-08-20"],
             ["srv-02", "1004", "CVE-2025-5555", "Servidor web", "High", "8.1", "2026-10-10"],
             ["srv-03", "1003", "CVE-2022-2222", "Librería vieja", "", "7.5", "2026-06-01"]])
        _csv(docs / "50-escaneos" / "known_exploited_vulnerabilities.csv",
             [["cveID", "vendorProject", "product", "vulnerabilityName", "dateAdded", "shortDescription", "requiredAction", "dueDate",
               "knownRansomwareCampaignUse", "forensicTriage", "notes", "cwes"],
              ["CVE-2024-3400", "Palo Alto Networks", "PAN-OS", "Command Injection", "2024-04-12", "x", "x", "2024-04-19", "Known", "No", "", "CWE-77"]])
        _csv(ref / "inventario-activos.csv", [["activo", "alcance", "criticidad"], ["srv-01", "sí", "alta"], ["srv-02", "sí", "media"],
                                              ["srv-03", "sí", "media"], ["srv-04", "sí", "alta"], ["laptop-99", "no", "baja"]])
        _csv(docs / "60-remediacion" / "excepciones.csv", [["vulnerabilidad", "activo", "aprobada_por", "vence"], ["CVE-2022-2222", "srv-03", "CISO", "2026-09-30"]])
        _csv(docs / "60-remediacion" / "seguimiento.csv", [["ticket", "activo", "vulnerabilidad", "estado", "fecha_cierre"],
                                                           ["TK-10", "srv-01", "CVE-2023-1111", "Cerrada", "2026-09-01"],
                                                           ["TK-11", "srv-01", "CVE-2024-3400", "Cerrada", "2026-09-15"],
                                                           ["TK-12", "srv-03", "CVE-2022-9999", "Cerrada", "2026-10-12"]])
        cfg["vulnerability"] = {"sla_days": {"Crítica": 15, "Alta": 30, "Media": 90, "Baja": 180}}
        r = guillermo(cfg, "2026-10", hoy)
        ok("Guillermo: plazo, KEV, excepción vencida, cierre sin escaneo que lo pruebe y cobertura",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("asset_not_scanned", "cobertura:srv_04"), ("kev_past_due", "kev:srv_01:CVE-2024-3400"),
            ("vuln_closed_without_rescan", "cierre:srv_01:CVE-2024-3400"), ("vuln_closed_without_rescan", "cierre:srv_03:CVE-2022-9999"),
            ("vuln_exception_expired", "excepcion:CVE-2022-2222:srv_03"), ("vuln_past_sla", "sla:srv_01:CVE-2024-3400"),
            ("vuln_past_sla", "sla:srv_03:CVE-2022-2222")])
        # El seguimiento y las excepciones en una sola tabla (CISO-18): lo mismo.
        antes_ = sorted((a["signal"], a["key"]) for a in r["alertas"])
        orig = {f: f.read_text(encoding="utf-8") for f in (docs / "60-remediacion" / "excepciones.csv", docs / "60-remediacion" / "seguimiento.csv")}
        for f in orig:
            f.unlink()
        _csv(docs / "60-remediacion" / "remediacion-y-excepciones.csv",
             [["Activo", "CVE", "Estado Remediación", "Fecha Cierre", "Tiene Excepción", "Aprobada Por", "Vencimiento Excepción"],
              ["srv-01", "CVE-2023-1111", "Cerrada", "2026-09-01", "No", "", ""], ["srv-01", "CVE-2024-3400", "Cerrada", "2026-09-15", "No", "", ""],
              ["srv-03", "CVE-2022-9999", "Cerrada", "2026-10-12", "No", "", ""], ["srv-03", "CVE-2022-2222", "Abierta", "", "Sí", "CISO", "2026-09-30"]])
        ok("Guillermo: seguimiento y excepciones en una sola tabla dan lo mismo (CISO-18)",
           sorted((a["signal"], a["key"]) for a in guillermo(cfg, "2026-10", hoy)["alertas"]), antes_)
        (docs / "60-remediacion" / "remediacion-y-excepciones.csv").unlink()
        for f, txt in orig.items():
            f.write_text(txt, encoding="utf-8")
        inv_ = (ref / "inventario-activos.csv").read_text(encoding="utf-8")
        seg_ = (docs / "60-remediacion" / "seguimiento.csv").read_text(encoding="utf-8")
        _csv(ref / "inventario-activos.csv", [["activo", "alcance", "criticidad", "producto", "version"], ["srv-01", "sí", "alta", "Exchange Server", "2016 CU23"],
                                              ["srv-02", "sí", "media", "Windows Server", "2022"], ["srv-03", "sí", "media", "Ubuntu", "18.04"],
                                              ["srv-04", "sí", "alta", "", ""], ["laptop-99", "no", "baja", "Windows", "10"]])
        _csv(ref / "fin-de-soporte.csv", [["producto", "version", "fin_soporte", "fuente"], ["Exchange Server", "2016", "2025-10-14", "https://learn.microsoft.com/lifecycle"],
                                          ["Windows Server", "2022", "2031-10-14", "https://learn.microsoft.com/lifecycle"], ["Ubuntu", "18.04", "2023-05-31", ""]])
        (docs / "60-remediacion" / "seguimiento.csv").write_text(seg_.rstrip("\n").replace("fecha_cierre", "fecha_cierre;evidencia") + "\n"
                                                                 "TK-13;srv-01;CVE-2024-3400;Mitigada;;\nTK-14;srv-02;CVE-2025-5555;Mitigada;;\n", encoding="utf-8")
        rg_ = guillermo(cfg, "2026-10", hoy)
        ok("Guillermo: el activo fuera de soporte con su fuente, la mitigación KEV sin evidencia; sin fuente no se compara y la que no es KEV no es señal",
           (sorted((a["signal"], a["key"]) for a in rg_["alertas"] if a["signal"] in ("asset_end_of_life", "kev_mitigated_without_evidence")),
            any("Ubuntu sin la fuente" in x["motivo"] for x in rg_["no_procesado"])),
           ([("asset_end_of_life", "fin_soporte:srv_01"), ("kev_mitigated_without_evidence", "mitigada:srv_01:CVE-2024-3400")], True))
        (docs / "60-remediacion" / "seguimiento.csv").write_text(seg_.rstrip("\n").replace("fecha_cierre", "fecha_cierre;evidencia") + "\n"
                                                                 "TK-13;srv-01;CVE-2024-3400;Mitigada;;60-remediacion/mitigacion-srv-01.pdf\n", encoding="utf-8")
        ok("Guillermo: la mitigación KEV con su evidencia ya no es vencida ni falta de evidencia",
           [a["key"] for a in guillermo(cfg, "2026-10", hoy)["alertas"] if a["signal"] in ("kev_past_due", "kev_mitigated_without_evidence")], [])
        (ref / "inventario-activos.csv").write_text(inv_, encoding="utf-8")
        (docs / "60-remediacion" / "seguimiento.csv").write_text(seg_, encoding="utf-8")
        (ref / "fin-de-soporte.csv").unlink()
        inv_ = (ref / "inventario-activos.csv").read_text(encoding="utf-8")
        (ref / "inventario-activos.csv").write_text("\n".join(l for l in inv_.splitlines() if not l.startswith("srv-02")) + "\n", encoding="utf-8")
        ok("Guillermo: lo que un escaneo de la ventana encontró y el inventario no tiene",
           [a["key"] for a in guillermo(cfg, "2026-10", hoy)["alertas"] if a["signal"] == "asset_not_in_inventory"], ["inventario:srv_02"])
        (ref / "inventario-activos.csv").write_text(inv_, encoding="utf-8")
        ok("Guillermo: lo que el último escaneo no encontró ya no está abierto",
           sorted((x["activo"], x["vulnerabilidad"]) for x in r["partes"]["vuln-sla"]["abiertas"]),
           [("srv-01", "CVE-2024-3400"), ("srv-02", "CVE-2025-5555"), ("srv-03", "CVE-2022-2222")])
        ok("Guillermo: la severidad de la fila sin severidad sale de su puntaje",
           next(x["severidad"] for x in r["partes"]["vuln-sla"]["abiertas"] if x["activo"] == "srv-03"), "alta")
        ok("Guillermo: lo de vulnerabilidades no se publica por omisión", r["partes"]["vuln-sla"]["publicar"], False)
        # Amparo.
        _csv(ref / "matriz-notificaciones.csv", [["destinatario", "cuando", "plazo_horas", "norma"],
                                                 ["Superintendencia", "crítica", "24", "Circular de ejemplo"],
                                                 ["Autoridad de datos", "datos personales", "72", "Ley de datos de ejemplo"],
                                                 ["Comité de riesgos", "todos", "48", "Política interna"]])
        _csv(ref / "calendario-continuidad.csv", [["prueba", "tipo", "sistema", "frecuencia_dias", "responsable"],
                                                  ["Plan de continuidad del core", "continuidad", "Core bancario", "365", "Ana"],
                                                  ["Restauración del core", "restauración", "Core bancario", "90", "Luis"],
                                                  ["Recuperación del centro alterno", "recuperación", "Centro de datos", "180", "Ana"]])
        cfg["incident"] = {"containment_hours": {"critica": 4, "alta": 24, "media": 72, "baja": 168}, "review_days": 15}
        escribir_json(est / "resiliencia" / "2026-10" / "ficha.json", {
            "incidents": [{"id": "INC-0101", "title": "Ransomware en un servidor", "severity": "crítica", "detected_at": "2026-09-01T08:00",
                           "contained_at": "2026-09-01T15:30", "closed_on": "2026-09-10", "personal_data": True, "customers_affected": False,
                           "notifications": [{"to": "Superintendencia Financiera", "at": "2026-09-02T06:00", "source": "70-incidentes/INC-0101_nota-super.pdf"},
                                             {"to": "Comité de riesgos", "at": "2026-09-01T18:00", "source": "70-incidentes/INC-0101_acta.pdf"}],
                           "source": "70-incidentes/INC-0101_informe.docx"},
                          {"id": "INC-0102", "severity": "media", "detected_at": "2026-10-01T09:00", "contained_at": "2026-10-02T10:00",
                           "closed_on": "2026-10-05", "notifications": [{"to": "Comité de riesgos", "at": "2026-10-04T09:00", "source": "70-incidentes/INC-0102_acta.pdf"}],
                           "source": "70-incidentes/INC-0102_informe.docx"}],
            "reviews": [{"incident": "INC-0102", "date": "2026-10-08", "source": "80-revisiones/INC-0102_revision.pdf"}],
            "tests": [{"test": "Plan de continuidad del core", "date": "2026-02-10", "result": "exitosa", "source": "90-continuidad/prueba-continuidad_2026-02-10.pdf"},
                      {"test": "Restauración del core", "date": "2026-06-01", "result": "exitosa", "source": "90-continuidad/prueba-restauracion_2026-06-01.pdf"}]})
        r = amparo(cfg, "2026-10", hoy)
        ok("Amparo: contención tarde, notificaciones tarde y sin hacer, sin revisión y pruebas vencidas",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("continuity_test_overdue", "prueba:recuperacion_del_centro_alterno"), ("incident_notification_late", "notificacion:INC-0101:autoridad_de_datos"),
            ("incident_notification_late", "notificacion:INC-0102:comite_de_riesgos"),
            ("incident_response_late", "contencion:INC-0101"), ("incident_without_review", "revision:INC-0101"),
            ("restore_test_overdue", "prueba:restauracion_del_core")])
        f_ = est / "resiliencia" / "2026-10" / "ficha.json"
        fi0 = leer_json(f_, {})
        fi = leer_json(f_, {})
        fi["incidents"][0].update({"first_evidence_at": "2026-07-10T03:00", "first_evidence_source": "70-incidentes/INC-0101_forense.pdf",
                                   "data_exfiltrated": True, "exfiltration_scope": {"categories": ["clientes"], "records": None},
                                   "extortion": {"deadline": "2026-10-20", "source": "70-incidentes/INC-0101_nota-extorsion.pdf"},
                                   "restricted_services": ["Core bancario", "Banca en línea"]})
        fi["incidents"][1].update({"first_evidence_at": "2026-09-25", "data_exfiltrated": True,
                                   "exfiltration_scope": {"categories": ["empleados"], "records": 1200},
                                   "extortion": {"deadline": "2026-10-18"}, "crisis_decision": {"date": "2026-10-12", "by": "Comité de crisis"},
                                   "restricted_services": ["Core bancario"]})
        escribir_json(f_, fi)
        rb_ = amparo(cfg, "2026-10", hoy)
        ok("Amparo: permanencia sobre el umbral, robo sin alcance, extorsión sin decisión y servicio restringido sin plan; con alcance, decisión y plan, nada",
           sorted((a["signal"], a["key"]) for a in rb_["alertas"] if a["signal"] in SENALES_DE["breach-check"]),
           [("containment_without_continuity_plan", "contencion_plan:INC-0101:banca_en_linea"), ("exfiltration_scope_undetermined", "alcance:INC-0101"),
            ("extortion_deadline_without_decision", "extorsion:INC-0101"), ("intrusion_dwell_over_threshold", "permanencia:INC-0101")])
        escribir_json(f_, fi0)
        # La matriz y el calendario en una sola tabla, el evento y el plazo en palabras, la prueba con fecha
        # programada (CISO-19); la revisión por severidad en días hábiles (CISO-20); una constancia sin hora.
        orig = {f: f.read_text(encoding="utf-8") for f in (ref / "matriz-notificaciones.csv", ref / "calendario-continuidad.csv")}
        for f in orig:
            f.unlink()
        _csv(ref / "matriz-notificaciones-continuidad.csv",
             [["Categoría", "Evento / Prueba", "Destinatario / Alcance", "Plazo / Fecha Programada"],
              ["Notificación", "Incidente cibernético crítico (P1)", "Superintendencia + Comité de riesgos", "dentro de las 24 horas de detectado"],
              ["Notificación", "Brecha de datos personales", "Autoridad de datos", "72 horas"],
              ["Notificación", "Incidente crítico", "Auditoría", "según la norma vigente"],
              ["Continuidad", "Plan de continuidad del core", "Core bancario", "2026-09-30"],
              ["Continuidad", "Restauración de respaldos del core", "Core bancario", "2026-06-01"]])
        cfg["incident"] = {"containment_hours": {"critica": 4, "alta": 24, "media": 72, "baja": 168},
                           "review_days": {"critica": 5, "media": 3}, "review_business_days": True}
        f_ = est / "resiliencia" / "2026-10" / "ficha.json"
        fi = leer_json(f_, {})
        fi["incidents"][0]["notifications"][0].pop("at")
        fi["tests"][1]["test"] = "Restauración de respaldos del core"
        escribir_json(f_, fi)
        r2 = amparo(cfg, "2026-10", hoy)
        ok("Amparo: una sola tabla de notificaciones y pruebas, la revisión en días hábiles por severidad (CISO-19, CISO-20)",
           sorted((a["signal"], a["key"]) for a in r2["alertas"]),
           [("continuity_test_overdue", "prueba:plan_de_continuidad_del_core"), ("incident_notification_late", "notificacion:INC-0101:autoridad_de_datos"),
            ("incident_notification_late", "notificacion:INC-0101:superintendencia"),
            ("incident_response_late", "contencion:INC-0101"), ("incident_without_review", "revision:INC-0101")])
        ok("Amparo: la constancia sin hora se dice así, no como no hecha",
           any("no dice la hora" in a["detail"] for a in r2["alertas"] if a["key"] == "notificacion:INC-0101:superintendencia"), True)
        ok("Amparo: el plazo que no es un número se dice", any("según la norma vigente" in x["motivo"] for x in r2["no_procesado"]), True)
        for f, txt in orig.items():
            f.write_text(txt, encoding="utf-8")
        (ref / "matriz-notificaciones-continuidad.csv").unlink()
        (t / "salida.md").write_text("lo que se mostró", encoding="utf-8")
        N.corrida(est, "notifications", t / "salida.md", "2026-10", None, hoy, r, "0.0.0")
        c = leer_json(est / "corridas.json", [])[-1]
        ok("la corrida queda en el formato común, con sus hallazgos por caso", (c["que"], c["hallazgos"], "INC-0101" in c["por_caso"]), ("notifications", 6, True))
    # La lista de activos escaneados (requerimiento 4.12): el activo que está en ella sin hallazgos salió limpio; el que
    # no está, no se escaneó. Y la revisión de accesos en tabla, con una revocación sin ejecutar.
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "00-referencia").mkdir()
        (d / "50-escaneos").mkdir()
        (d / "20-accesos").mkdir()
        _csv(d / "00-referencia" / "inventario-activos.csv", [["activo_id", "ip", "en_alcance_escaneo"], ["ACT-1", "10.0.0.1", "Sí"],
                                                              ["ACT-2", "10.0.0.2", "Sí"], ["ACT-3", "10.0.0.3", "Sí"], ["ACT-4", "10.0.0.4", "No"]])
        cab = ["activo_id", "hostname", "cve", "severidad_escaner", "cvss_score", "estado", "fecha_primera_deteccion"]
        _csv(d / "50-escaneos" / "escaneo_2026-09-01.csv", [cab, ["ACT-1", "h1", "CVE-2024-0001", "Alta", "8.1", "Activo", "2026-09-01"],
                                                             ["ACT-2", "h2", "CVE-2024-0002", "Alta", "8.1", "Activo", "2026-09-01"]])
        _csv(d / "50-escaneos" / "escaneo_2026-10-01.csv", [cab, ["ACT-1", "h1", "CVE-2024-0001", "Alta", "8.1", "Activo", "2026-09-01"]])
        _csv(d / "50-escaneos" / "activos-escaneados_2026-10-01.csv", [["activo_id", "ip", "fecha_escaneo"], ["ACT-1", "10.0.0.1", "2026-10-01"],
                                                                        ["ACT-2", "10.0.0.2", "2026-10-01"]])
        _csv(d / "20-accesos" / "SYS-01_revision-accesos_2026-09-20.csv", [["usuario", "estado_cuenta", "decision", "fecha_ejecucion"],
                                                                          ["USR-1", "Activa", "Mantener", ""], ["USR-2", "Activa", "Revocar", ""],
                                                                          ["USR-3", "Inactiva", "Revocar", "2026-09-21"]])
        cfg = {"_docs": d, "_estado": d / "e", "entity": {"country": "GT", "id": "1", "name": "x"}, "period": "2026-10",
               "vulnerability": {"sla_days": {"alta": 30}}}
        g = guillermo(cfg, "2026-10", hoy)
        ok("la lista de activos escaneados: ACT-3 no se escaneó, ACT-4 está fuera de alcance",
           [a["key"] for a in g["alertas"] if a["signal"] == "asset_not_scanned"], ["cobertura:act_3"])
        ok("la lista de activos escaneados: ACT-2 salió limpio y su vulnerabilidad ya no está abierta",
           sorted(x["activo"] for x in g["partes"]["vuln-sla"]["abiertas"]), ["h1"])
        a = alexis(cfg, "2026-10", hoy)
        ok("la revisión de accesos en tabla: la revocación sin fecha de ejecución es una señal, la ejecutada no",
           [x["key"] for x in a["alertas"] if x["signal"] == "access_change_not_executed"], ["revocacion:sys_01:usr_2"])
    # Guillermo · las pruebas de penetración; Amparo · los respaldos contra el RPO.
    import tempfile as _tfs
    with _tfs.TemporaryDirectory() as ts_:
        ds = Path(ts_)
        (ds / "60-remediacion").mkdir()
        (ds / "60-remediacion" / "pentest.csv").write_text("hallazgo;prueba;severidad;informe;estado;cierre;retest\nPT-1;Externa 2026;crítica;2026-09-01;abierto;;\n"
                                                         "PT-2;Externa 2026;media;2026-09-01;abierto;;\nPT-3;Externa 2026;alta;2026-08-01;cerrado;2026-08-20;\n"
                                                         "PT-4;Externa 2026;alta;2026-08-01;cerrado;2026-08-20;2026-09-10\n", encoding="utf-8")
        (ds / "10-controles").mkdir()
        (ds / "10-controles" / "excepciones.csv").write_text("excepcion;control;responsable;aprobada_por;vence;estado;compensatorio\n"
                                                             "EX-1;A.8.5;Infraestructura;CISO;2026-08-31;vigente;MFA en VPN\nEX-2;A.8.13;;CISO;2026-12-31;vigente;\n"
                                                             "EX-3;A.5.15;Operaciones;;2026-12-31;vigente;\nEX-4;A.8.8;TI;CISO;2026-07-31;cerrada;\n", encoding="utf-8")
        re_ = excepciones({"_docs": ds}, dt.date(2026, 10, 1))
        ok("excepciones: la vencida, la que no tiene responsable y la que no tiene aprobación; la cerrada no",
           sorted((a["signal"], a["key"]) for a in re_["alertas"]),
           [("exception_expired", "excepcion:ex_1"), ("exception_without_approval", "aprobacion:ex_3"), ("exception_without_owner", "responsable:ex_2")])
        (ds / "20-accesos").mkdir(exist_ok=True)
        (ds / "20-accesos" / "usuarios.csv").write_text(
            "userPrincipalName,displayName,userType,accountEnabled,Last interactive sign-in date\n"
            "ana@banco.test,Ana,Member,True,\n"
            "consultor_ext#EXT#@banco.test,Consultor,Guest,True,\"{'lastSignInDateTime': '2026-04-02T10:00:00Z'}\"\n"
            "auditor_ext#EXT#@banco.test,Auditor,Guest,True,2026-09-20\n"
            "soporte_ext#EXT#@banco.test,Soporte,Guest,True,2026-09-25\n"
            "viejo_ext#EXT#@banco.test,Viejo,Guest,False,2025-01-01\n"
            "nuevo_ext#EXT#@banco.test,Nuevo,Guest,True,\n", encoding="utf-8")
        (ds / "20-accesos" / "invitados.csv").write_text("cuenta;patrocinador;vence\nconsultor_ext#EXT#@banco.test;Gerente de TI;2027-03-31\n"
                                                         "auditor_ext#EXT#@banco.test;;2027-01-31\nsoporte_ext#EXT#@banco.test;Operaciones;2026-08-31\n"
                                                         "nuevo_ext#EXT#@banco.test;Riesgos;2027-06-30\n", encoding="utf-8")
        (ds / "20-accesos" / "facultades-pago.csv").write_text("identidad;sistema;inicia;aprueba\ntesorero1;banca empresarial;sí;no\n"
                                                               "jefe_tesoreria;banca empresarial;sí;sí\nproveedor_nomina;ERP;no;sí\n", encoding="utf-8")
        ri_ = identidades({"_docs": ds}, dt.date(2026, 10, 1))
        ok("identidades: el invitado inactivo y el que nunca entró, el sin patrocinador, el vencido y el que no está en el registro; quien inicia y aprueba pagos; el deshabilitado no",
           sorted((a["signal"], a["key"]) for a in ri_["alertas"]),
           [("guest_account_inactive", "inactivo:consultor_ext_ext_banco_test"), ("guest_account_inactive", "inactivo:nuevo_ext_ext_banco_test"),
            ("guest_account_unowned", "invitado:auditor_ext_ext_banco_test"), ("guest_account_unowned", "invitado:soporte_ext_ext_banco_test"),
            ("payment_sod_conflict", "pagos:jefe_tesoreria:banca_empresarial")])
        (ds / "20-accesos" / "usuarios.csv").write_text("userPrincipalName,userType,accountEnabled\nsin_registro#EXT#@banco.test,Guest,True\n", encoding="utf-8")
        ri_ = identidades({"_docs": ds}, dt.date(2026, 10, 1))
        ok("identidades: sin la columna del último inicio de sesión no se compara la inactividad, y lo dice; el que no está en el registro sí",
           ([(a["signal"], a["key"]) for a in ri_["alertas"] if a["signal"] != "payment_sod_conflict"], len(ri_["no_procesado"])), ([("guest_account_unowned", "invitado:sin_registro_ext_banco_test")], 1))
        (ds / "20-accesos" / "accesos-remotos.csv").write_text("tercero;sistema;tipo;habilitado;aprobado_por;vence\n"
                                                                "Frío Industrial;Cuartos fríos;OT;sí;Gerente de operaciones;2027-01-31\n"
                                                                "Soporte ERP;ERP;TI;sí;;2027-02-28\nMantenimiento ATM;Cajeros;OT;sí;Jefe de canales;\n"
                                                                "Proveedor anterior;Core;TI;sí;CISO;2026-09-30\nAuditor;Core;TI;no;;\n", encoding="utf-8")
        (ds / "20-accesos" / "agentes-ia.csv").write_text("agente;dueno;identidad;permisos;registro_actividad;estado\n"
                                                          "Asistente de cartera;Gerente de cartera;svc-agente-cartera;lectura de cartera;sí;en uso\n"
                                                          "Bot de conciliación;;svc-bot-conc;escritura contable;sí;en uso\n"
                                                          "Agente de soporte;Mesa de ayuda;;tickets;no;en uso\nPiloto viejo;;;;no;retirado\n", encoding="utf-8")
        ri_ = identidades({"_docs": ds}, dt.date(2026, 10, 1))
        ok("identidades: el acceso remoto sin aprobación, sin vencimiento o vencido; el agente de IA sin dueño, identidad o registro; el revocado y el retirado no",
           sorted((a["signal"], a["key"]) for a in ri_["alertas"] if a["signal"] in ("vendor_remote_access_uncontrolled", "ai_agent_without_controls")),
           [("ai_agent_without_controls", "agente:agente_de_soporte"), ("ai_agent_without_controls", "agente:bot_de_conciliacion"),
            ("vendor_remote_access_uncontrolled", "remoto:mantenimiento_atm:cajeros"), ("vendor_remote_access_uncontrolled", "remoto:proveedor_anterior:core"),
            ("vendor_remote_access_uncontrolled", "remoto:soporte_erp:erp")])
        for f in ("usuarios.csv", "invitados.csv", "facultades-pago.csv", "accesos-remotos.csv", "agentes-ia.csv"):
            (ds / "20-accesos" / f).unlink()
        rp_ = pentest({"_docs": ds, "vulnerability": {"sla_days": {"critica": 15, "alta": 30, "media": 90}}}, dt.date(2026, 10, 1))
        ok("pentest: el crítico vencido y el cerrado sin retest", sorted((a["signal"], a["key"]) for a in rp_["alertas"]),
           [("pentest_closed_without_retest", "retest:pt_3"), ("pentest_finding_past_sla", "pentest:pt_1")])
        (ds / "90-continuidad").mkdir()
        (ds / "90-continuidad" / "bia.csv").write_text("sistema;rpo_horas;rto_horas\nCore;24;4\nCorreo;48;24\nNómina;24;8\n", encoding="utf-8")
        (ds / "90-continuidad" / "respaldos.csv").write_text("sistema;fecha;hora;resultado\nCore;2026-09-28;01:00;exitoso\nCore;2026-09-29;01:00;fallido\nCore;2026-09-30;01:00;exitoso\n"
                                                           "Correo;2026-09-29;02:00;exitoso\nCorreo;2026-09-30;02:00;exitoso\n", encoding="utf-8")
        rr_ = respaldos({"_docs": ds}, dt.date(2026, 9, 30))
        ok("respaldos: el core pasó 48 horas sin respaldo con RPO de 24, y la nómina no tiene ninguno", sorted(a["key"] for a in rr_["alertas"]),
           ["respaldo:core", "respaldo:nomina"])
    print(f"\n{'OK' if not fallas else str(len(fallas)) + ' FALLAS'}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
