#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Todo lo que se mide de Criterio, día por día: de dónde llega la gente al repositorio, qué páginas
del portal ve y cómo rinde cada video. Lo complementa scripts/descargas.py, que guarda las descargas.

    python3 scripts/medicion.py github  --dir historial     procedencia y páginas vistas del repositorio
    python3 scripts/medicion.py portal  --dir historial     visitas del portal, por página y por fuente (Google Analytics 4)
    python3 scripts/medicion.py youtube --dir historial     vistas, minutos y retención de cada video (YouTube Analytics)
    python3 scripts/medicion.py autorizar --secreto client_secret.json   el permiso de lectura de Google, una vez
    python3 scripts/medicion.py todo --dir historial --desde 2026-10-01   una vez: la historia del portal y de YouTube
    python3 scripts/medicion.py selftest

**Cada fuente escribe su CSV y cada día se guarda una vez, con su última lectura.** Los últimos días
se vuelven a leer en cada corrida porque las plataformas los completan con retraso; uno más viejo no
cambia. El flujo diario (`.github/workflows/descargas.yml`) los guarda en la rama `descargas`, junto
al historial de las descargas.

**GitHub** da la procedencia y las páginas más vistas de los últimos catorce días, no día por día: cada
captura guarda la ventana del día en que corre (`procedencia.csv`). Usa el mismo TRAFFIC_TOKEN de las
descargas.

**El portal y YouTube** se leen con un solo permiso de Google, de solo lectura, que `autorizar` pide
una vez en el navegador de quien administra el canal y la propiedad de Analytics, con el mismo
client_secret.json de las subidas: GOOGLE_TOKEN es el JSON que deja. El portal se mide con Google
Analytics 4 —GA4_PROPIEDAD es el número de la propiedad; si falta o no sirve, se encuentra por el ID de
medición del portal— y escribe
`portal.csv` (fecha, página, vistas, usuarios) y `portal-fuentes.csv` (fecha, fuente, medio, sesiones).
YouTube se mide con YouTube Analytics y escribe `youtube.csv` (fecha, video, vistas, minutos vistos,
porcentaje visto en promedio, suscriptores ganados).

Sin la credencial de una fuente, esa fuente avisa y no escribe nada; las demás siguen. Este script
nunca escribe una credencial en un archivo del repositorio.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from descargas import SinAcceso, _api  # noqa: E402

REPO = "josenanez/criterio"
RELEER = 3  # días que se vuelven a leer en cada corrida: las plataformas los completan con retraso
ALCANCE = ["https://www.googleapis.com/auth/yt-analytics.readonly", "https://www.googleapis.com/auth/youtube.readonly",
           "https://www.googleapis.com/auth/analytics.readonly"]

TABLAS = {
    "procedencia.csv": ["fecha", "tipo", "nombre", "vistas", "unicos"],
    "portal.csv": ["fecha", "pagina", "vistas", "usuarios"],
    "portal-fuentes.csv": ["fecha", "fuente", "medio", "sesiones"],
    "youtube.csv": ["fecha", "video", "vistas", "minutos", "porcentaje_visto", "suscriptores"],
}
LLAVES = {"procedencia.csv": ("fecha", "tipo", "nombre"), "portal.csv": ("fecha", "pagina"),
          "portal-fuentes.csv": ("fecha", "fuente", "medio"), "youtube.csv": ("fecha", "video")}


# ---------------------------------------------------------------- el historial de cada tabla

def leer(ruta: Path) -> list[dict]:
    if not ruta.is_file():
        return []
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fusionar(nombre: str, previas: list[dict], nuevas: list[dict]) -> list[dict]:
    """Las filas nuevas reemplazan a las de sus mismos días; los días que no llegaron quedan como estaban."""
    dias = {r["fecha"] for r in nuevas}
    llave = LLAVES[nombre]
    out = {tuple(r[k] for k in llave): r for r in previas if r["fecha"] not in dias}
    out.update({tuple(str(r[k]) for k in llave): r for r in nuevas})
    return [out[k] for k in sorted(out)]


def guardar(carpeta: Path, nombre: str, nuevas: list[dict]) -> int:
    ruta = carpeta / nombre
    filas = fusionar(nombre, leer(ruta), nuevas)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=TABLAS[nombre], extrasaction="ignore")
        w.writeheader()
        w.writerows(filas)
    return len(filas)


# ---------------------------------------------------------------- GitHub

def filas_github(referentes: list, rutas: list, hoy: str) -> list[dict]:
    """La ventana de catorce días que GitHub da hoy: de dónde llegó la gente y qué páginas vio."""
    out = [{"fecha": hoy, "tipo": "referente", "nombre": x.get("referrer"), "vistas": int(x.get("count") or 0),
            "unicos": int(x.get("uniques") or 0)} for x in referentes or []]
    out += [{"fecha": hoy, "tipo": "pagina", "nombre": x.get("path"), "vistas": int(x.get("count") or 0),
             "unicos": int(x.get("uniques") or 0)} for x in rutas or []]
    return out


def github(carpeta: Path, hoy: str) -> str:
    try:
        filas = filas_github(_api(f"repos/{REPO}/traffic/popular/referrers"), _api(f"repos/{REPO}/traffic/popular/paths"), hoy)
    except SinAcceso as e:
        return f"github: no se leyó ({e})"
    n = guardar(carpeta, "procedencia.csv", filas)
    return f"github: {len(filas)} filas de la ventana de hoy · procedencia.csv con {n}"


# ---------------------------------------------------------------- Google Analytics 4

def filas_ga(respuesta: dict, campos: list[str]) -> list[dict]:
    """Las filas de un informe de la API de datos de GA4: las dimensiones y las métricas, en orden."""
    out = []
    for r in respuesta.get("rows") or []:
        valores = [x.get("value") for x in r.get("dimensionValues") or []] + [x.get("value") for x in r.get("metricValues") or []]
        fila = dict(zip(campos, valores))
        if "fecha" in fila and len(fila["fecha"] or "") == 8:
            fila["fecha"] = f"{fila['fecha'][:4]}-{fila['fecha'][4:6]}-{fila['fecha'][6:]}"
        out.append(fila)
    return out


def _primera_llave(crudo: str) -> dict:
    return json.loads(crudo[crudo.index("{"):])


def _sesion():
    """Una sesión autorizada de Google con GOOGLE_TOKEN; None si falta."""
    crudo = os.environ.get("GOOGLE_TOKEN")
    if not crudo:
        return None
    from google.auth.transport.requests import AuthorizedSession  # noqa: PLC0415
    from google.oauth2.credentials import Credentials  # noqa: PLC0415
    # El JSON empieza en la primera llave: lo que haya antes —el aviso «Please visit this URL…» que la
    # autorización imprimía en la misma salida— no es parte del permiso.
    if "{" not in crudo:
        raise ValueError("GOOGLE_TOKEN no trae un JSON: vuelve a correr autorizar")
    return AuthorizedSession(Credentials.from_authorized_user_info(_primera_llave(crudo), ALCANCE))


MEDICION_PORTAL = "G-8CH1DYVBTH"  # el ID de medición del portal, el que dice su página de privacidad


def propiedad_de(resumenes: dict, flujos: dict, medicion: str) -> str | None:
    """El número de la propiedad cuyo flujo web tiene ese ID de medición. `flujos` va de la propiedad
    («properties/123») a la respuesta de su lista de flujos de datos."""
    for cuenta in resumenes.get("accountSummaries") or []:
        for p in cuenta.get("propertySummaries") or []:
            for f in (flujos.get(p.get("property")) or {}).get("dataStreams") or []:
                if (f.get("webStreamData") or {}).get("measurementId") == medicion:
                    return p["property"].split("/")[-1]
    return None


def buscar_propiedad(s) -> str | None:
    """Sin el número de la propiedad, se encuentra con el ID de medición del portal (Analytics Admin API)."""
    r = s.get("https://analyticsadmin.googleapis.com/v1beta/accountSummaries", params={"pageSize": 200}, timeout=60)
    if r.status_code != 200:
        return None
    resumenes = r.json()
    flujos = {}
    for cuenta in resumenes.get("accountSummaries") or []:
        for p in cuenta.get("propertySummaries") or []:
            f = s.get(f"https://analyticsadmin.googleapis.com/v1beta/{p['property']}/dataStreams", timeout=60)
            flujos[p["property"]] = f.json() if f.status_code == 200 else {}
    return propiedad_de(resumenes, flujos, MEDICION_PORTAL)


def portal(carpeta: Path, hoy: dt.date, desde: str | None = None) -> str:
    s = _sesion()
    if not s:
        return "portal: no se leyó (falta GOOGLE_TOKEN)"
    prop = os.environ.get("GA4_PROPIEDAD", "").strip()
    nota = ""
    prueba = s.post(f"https://analyticsdata.googleapis.com/v1beta/properties/{prop}:runReport", json={
        "dateRanges": [{"startDate": "yesterday", "endDate": "today"}], "metrics": [{"name": "sessions"}]}, timeout=60) if prop.isdigit() else None
    if prueba is None or prueba.status_code != 200:
        hallada = buscar_propiedad(s)
        if not hallada:
            return (f"portal: no se leyó: GA4_PROPIEDAD «{prop}» no es una propiedad que este permiso pueda leer, y no se "
                    f"encontró la del portal por su ID de medición {MEDICION_PORTAL} (¿está activada Google Analytics Admin API?)")
        nota = f" · la propiedad del portal es {hallada}: guárdala en GA4_PROPIEDAD"
        prop = hallada
    url = f"https://analyticsdata.googleapis.com/v1beta/properties/{prop}:runReport"
    desde = desde or (hoy - dt.timedelta(days=RELEER)).isoformat()
    rango = [{"startDate": desde, "endDate": hoy.isoformat()}]
    pag = s.post(url, json={"dateRanges": rango, "dimensions": [{"name": "date"}, {"name": "pagePath"}],
                            "metrics": [{"name": "screenPageViews"}, {"name": "activeUsers"}], "limit": 10000}, timeout=60)
    fue = s.post(url, json={"dateRanges": rango, "dimensions": [{"name": "date"}, {"name": "sessionSource"}, {"name": "sessionMedium"}],
                            "metrics": [{"name": "sessions"}], "limit": 10000}, timeout=60)
    if pag.status_code != 200 or fue.status_code != 200:
        return f"portal: la API respondió {pag.status_code} y {fue.status_code}: {(pag.text if pag.status_code != 200 else fue.text)[:300]}"
    a = guardar(carpeta, "portal.csv", filas_ga(pag.json(), ["fecha", "pagina", "vistas", "usuarios"]))
    b = guardar(carpeta, "portal-fuentes.csv", filas_ga(fue.json(), ["fecha", "fuente", "medio", "sesiones"]))
    return f"portal: desde {desde} · portal.csv con {a} filas · portal-fuentes.csv con {b}{nota}"


# ---------------------------------------------------------------- YouTube

def filas_youtube(respuesta: dict) -> list[dict]:
    """El informe de YouTube Analytics por día y por video."""
    nombres = [c["name"] for c in respuesta.get("columnHeaders") or []]
    mapa = {"day": "fecha", "video": "video", "views": "vistas", "estimatedMinutesWatched": "minutos",
            "averageViewPercentage": "porcentaje_visto", "subscribersGained": "suscriptores"}
    return [{mapa.get(k, k): v for k, v in zip(nombres, r)} for r in respuesta.get("rows") or []]


def youtube(carpeta: Path, hoy: dt.date, desde: str | None = None) -> str:
    """YouTube Analytics no da día y video juntos para todo el canal: primero los videos con vistas en
    la ventana, después cada uno día por día."""
    s = _sesion()
    if not s:
        return "youtube: no se leyó (falta GOOGLE_TOKEN; corre autorizar una vez)"
    desde = desde or (hoy - dt.timedelta(days=RELEER)).isoformat()
    url, metricas = "https://youtubeanalytics.googleapis.com/v2/reports", "views,estimatedMinutesWatched,averageViewPercentage,subscribersGained"
    base = {"ids": "channel==MINE", "startDate": desde, "endDate": hoy.isoformat(), "metrics": metricas}
    r = s.get(url, params={**base, "dimensions": "video", "sort": "-views", "maxResults": 200}, timeout=60)
    if r.status_code != 200:
        return f"youtube: la API respondió {r.status_code}: {r.text[:300]}"
    videos = [x["video"] for x in filas_youtube(r.json())]
    filas = []
    for v in videos:
        d = s.get(url, params={**base, "dimensions": "day", "filters": f"video=={v}", "sort": "day"}, timeout=60)
        if d.status_code != 200:
            return f"youtube: la API respondió {d.status_code} para el video {v}: {d.text[:300]}"
        filas += [dict(x, video=v) for x in filas_youtube(d.json())]
    n = guardar(carpeta, "youtube.csv", filas)
    return f"youtube: desde {desde} · {len(videos)} videos con vistas · youtube.csv con {n} filas"


def autorizar(secreto: Path) -> int:
    """El permiso de lectura del canal y de Analytics, una vez, en el navegador de quien los administra.
    Imprime el JSON que va en el secreto GOOGLE_TOKEN del repositorio; no lo guarda en ninguna parte."""
    from google_auth_oauthlib.flow import InstalledAppFlow  # noqa: PLC0415
    flujo = InstalledAppFlow.from_client_secrets_file(str(secreto), ALCANCE)
    print("Se abre el navegador: entra con la cuenta dueña del canal y de Analytics.", file=sys.stderr)
    cred = flujo.run_local_server(port=0, authorization_prompt_message="", success_message="Listo: ya puedes cerrar esta pestaña.")
    print(cred.to_json())
    return 0


# ---------------------------------------------------------------- la prueba

def selftest() -> int:
    fallas = []

    def ok(nombre, obtenido, esperado):
        bien = obtenido == esperado
        fallas.extend([] if bien else [nombre])
        print(f"  {'ok  ' if bien else 'FALLA'} {nombre}" + ("" if bien else f": {obtenido!r} ≠ {esperado!r}"))

    g = filas_github([{"referrer": "linkedin.com", "count": 9, "uniques": 7}], [{"path": "/josenanez/criterio", "count": 40, "uniques": 20}], "2026-12-05")
    ok("github: un referente y una página", [(x["tipo"], x["nombre"], x["vistas"]) for x in g],
       [("referente", "linkedin.com", 9), ("pagina", "/josenanez/criterio", 40)])
    ga = filas_ga({"rows": [{"dimensionValues": [{"value": "20261204"}, {"value": "/agents"}],
                             "metricValues": [{"value": "31"}, {"value": "12"}]}]}, ["fecha", "pagina", "vistas", "usuarios"])
    ok("portal: la fecha de GA4 queda en ISO", ga, [{"fecha": "2026-12-04", "pagina": "/agents", "vistas": "31", "usuarios": "12"}])
    yt = filas_youtube({"columnHeaders": [{"name": "day"}, {"name": "video"}, {"name": "views"}, {"name": "estimatedMinutesWatched"},
                                          {"name": "averageViewPercentage"}, {"name": "subscribersGained"}],
                        "rows": [["2026-12-04", "abc123", 50, 80, 41.5, 2]]})
    ok("youtube: las columnas con su nombre", yt, [{"fecha": "2026-12-04", "video": "abc123", "vistas": 50, "minutos": 80,
                                                     "porcentaje_visto": 41.5, "suscriptores": 2}])
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        guardar(d, "portal.csv", [{"fecha": "2026-12-03", "pagina": "/", "vistas": 5, "usuarios": 4},
                                  {"fecha": "2026-12-04", "pagina": "/", "vistas": 1, "usuarios": 1}])
        guardar(d, "portal.csv", [{"fecha": "2026-12-04", "pagina": "/", "vistas": 9, "usuarios": 6}])
        ok("cada día con su última lectura, los demás como estaban",
           [(r["fecha"], r["vistas"]) for r in leer(d / "portal.csv")], [("2026-12-03", "5"), ("2026-12-04", "9")])
    ok("portal: la propiedad sale de su ID de medición",
       propiedad_de({"accountSummaries": [{"propertySummaries": [{"property": "properties/111"}, {"property": "properties/222"}]}]},
                    {"properties/111": {"dataStreams": [{"webStreamData": {"measurementId": "G-OTRO"}}]},
                     "properties/222": {"dataStreams": [{"webStreamData": {"measurementId": MEDICION_PORTAL}}]}}, MEDICION_PORTAL), "222")
    os.environ["GOOGLE_TOKEN"] = "Please visit this URL to authorize this application: https://x\n"
    ok("un permiso con el aviso delante no se lee como JSON vacío", _primera_llave(os.environ["GOOGLE_TOKEN"] + '{"a": 1}'), {"a": 1})
    os.environ.pop("GOOGLE_TOKEN", None)
    ok("sin credencial, la fuente avisa y no escribe", youtube(Path(tempfile.gettempdir()) / "nada", dt.date(2026, 12, 5)).startswith("youtube: no se leyó"), True)
    print("OK" if not fallas else f"{len(fallas)} FALLAS")
    return 1 if fallas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Todo lo que se mide de Criterio, día por día.")
    ap.add_argument("accion", choices=["github", "portal", "youtube", "todo", "autorizar", "selftest"])
    ap.add_argument("--dir", type=Path, default=Path("historial"))
    ap.add_argument("--secreto", type=Path)
    ap.add_argument("--desde", default=None, help="AAAA-MM-DD: trae la historia desde ese día (el portal y YouTube), una vez")
    a = ap.parse_args()
    if a.accion == "selftest":
        return selftest()
    if a.accion == "autorizar":
        if not a.secreto:
            ap.error("--secreto es el client_secret.json de la aplicación de escritorio, el de las subidas")
        return autorizar(a.secreto)
    hoy = dt.datetime.now(dt.timezone.utc).date()
    desde = a.desde or os.environ.get("MEDICION_DESDE") or None
    fuentes = {"github": lambda: github(a.dir, hoy.isoformat()), "portal": lambda: portal(a.dir, hoy, desde),
               "youtube": lambda: youtube(a.dir, hoy, desde)}
    for nombre in (fuentes if a.accion == "todo" else [a.accion]):
        try:
            print(fuentes[nombre]())
        except Exception as e:  # noqa: BLE001 · una fuente que falla no detiene a las demás
            print(f"{nombre}: falló ({type(e).__name__}: {e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
