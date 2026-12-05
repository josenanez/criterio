#!/usr/bin/env python3
"""Sube a YouTube el catálogo que genera scripts/youtube.py: el título, la descripción con sus
capítulos y las etiquetas de cada video, cada uno solo en su idioma: el video en español y su gemelo
grabado en inglés no llevan la traducción del otro —con ella, quien tiene YouTube en español veía el
video en inglés con el título en español, y el canal parecía tener videos repetidos—. Si un video ya
tiene esa traducción publicada, la sincronización la quita: cada video queda con la de su propio
idioma, igual a su título y su descripción, porque YouTube no toma una lista de traducciones vacía.

    python3 docs/video/sync_youtube.py --secreto client_secret.json            muestra qué cambiaría; no sube nada
    python3 docs/video/sync_youtube.py --secreto client_secret.json --aplicar  sube los cambios
    python3 docs/video/sync_youtube.py ... --solo EXM3bMVS09s                  solo ese video
    python3 docs/video/sync_youtube.py --secreto client_secret.json --subir --aplicar --videos .pruebas/videos/youtube \
        --portal ~/Projects/JoseNanez/jf-amplify-portal                         sube los videos nuevos y deja todo al día

**Los videos retirados.** `retirados.json` dice qué videos ya no van: cada uno con su motivo y, si lo
reemplaza otro, cuál. Al sincronizar, cada uno pasa a privado —sigue en el canal y se puede volver a
publicar desde YouTube Studio— y sale de las listas de reproducción. Borrarlo para siempre pide
`--borrar` y, en la terminal, escribir el identificador de cada video: sin eso, nada se borra. Pasar a
privado o sacar de una lista cuesta 50 unidades; borrar, 50.

**Los videos nuevos (--subir).** `por_subir.json` dice qué videos están grabados y todavía no están en el
canal, con su archivo, su título y su transcripción; el archivo se busca en `--videos` (por omisión,
docs/video/youtube/, que no se versiona). Cada uno se sube completo —el título, la descripción con sus
capítulos, las etiquetas y la categoría de los demás—, su identificador queda en videos.json y sale de
por_subir.json. Después se rehace el catálogo (scripts/youtube.py), así que la descripción de cada video
enlaza a su gemelo en el otro idioma, y se sincroniza todo el canal como siempre. Con `--portal`, se
regenera también lib/criterioVideos.ts del portal. En los dos repositorios queda un commit con lo que
cambió; nada se empuja: eso lo hace quien lo corre. Subir un video cuesta 1 unidad de su propia cuota
(100 subidas al día); un video que ya tiene identificador nunca se vuelve a subir.

Lo corre el dueño del canal en su equipo. La primera vez abre el navegador para que autorice el acceso
(OAuth 2.0, alcance youtube.force-ssl); el permiso queda en ~/.config/criterio-youtube/token.json, fuera
del repositorio, y `client_secret.json` es el que se descarga de Google Cloud Console para una
«aplicación de escritorio». Ninguno de los dos se versiona.

Sin --aplicar no escribe nada: trae cada video y muestra, campo por campo, lo que está publicado y lo
que quedaría, y cómo quedaría el orden de cada lista de reproducción de `listas` en videos.json. Con --aplicar sube solo los videos que cambian, conservando la categoría, y la traducción
al inglés de los demás idiomas que ya tenga el video. Cada actualización cuesta 50 unidades de la cuota
diaria de la API (10.000 por defecto); cada consulta, una.

    pip install google-api-python-client google-auth-oauthlib
"""
from __future__ import annotations

import argparse
import difflib
import json
import sys
import subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CATALOGO = AQUI / "youtube_catalog.json"
REGISTRO = AQUI / "videos.json"
POR_SUBIR = AQUI / "por_subir.json"
RETIRADOS = AQUI / "retirados.json"
TOKEN = Path.home() / ".config" / "criterio-youtube" / "token.json"
ALCANCE = ["https://www.googleapis.com/auth/youtube.force-ssl"]


def credenciales(secreto: Path):
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    cred = Credentials.from_authorized_user_file(str(TOKEN), ALCANCE) if TOKEN.exists() else None
    if cred and cred.valid:
        return cred
    renovado = False
    if cred and cred.expired and cred.refresh_token:
        try:
            cred.refresh(Request())
            renovado = True
        except Exception:
            # Una app en modo de prueba de Google vence su permiso a los siete días: se pide de nuevo.
            renovado = False
    if not renovado:
        cred = InstalledAppFlow.from_client_secrets_file(str(secreto), ALCANCE).run_local_server(port=0)
    TOKEN.parent.mkdir(parents=True, exist_ok=True)
    TOKEN.write_text(cred.to_json(), encoding="utf-8")
    TOKEN.chmod(0o600)
    return cred


# Los idiomas de los videos del catálogo: su traducción la decide el catálogo, también para quitarla.
MANEJADOS = ("es", "en")


def deseado(actual: dict, v: dict, idioma: str, otros: list[str]) -> tuple[dict, dict]:
    sn = dict(actual["snippet"])
    for k in ("thumbnails", "localized", "channelTitle", "publishedAt", "channelId", "liveBroadcastContent"):
        sn.pop(k, None)
    sn.update(title=v[idioma]["title"], description=v[idioma]["description"], tags=v["tags"],
              defaultLanguage=idioma, defaultAudioLanguage=idioma)
    # Las traducciones que el catálogo maneja (español e inglés) quedan solo si el catálogo las pide; una
    # de otro idioma que alguien agregó en YouTube Studio se conserva.
    loc = {l: x for l, x in (actual.get("localizations") or {}).items() if l not in MANEJADOS or l in otros}
    for l in otros:
        loc[l] = {"title": v[l]["title"], "description": v[l]["description"]}
    return sn, loc


def diferencias(actual: dict, sn: dict, loc: dict) -> list[str]:
    out = []
    a = actual["snippet"]
    for campo in ("title", "description", "tags", "defaultLanguage", "defaultAudioLanguage"):
        antes, despues = a.get(campo), sn.get(campo)
        # YouTube devuelve las etiquetas en su propio orden: las mismas etiquetas en otro orden no son
        # un cambio, y subirlas otra vez solo gasta cuota.
        if antes == despues or (campo == "tags" and sorted(antes or []) == sorted(despues or [])):
            continue
        if campo == "description":
            d = difflib.unified_diff((antes or "").splitlines(), despues.splitlines(), "publicado", "catálogo", lineterm="", n=1)
            out.append("  description:\n    " + "\n    ".join(d))
        else:
            out.append(f"  {campo}:\n    - {antes!r}\n    + {despues!r}")
    for l, x in loc.items():
        antes = (actual.get("localizations") or {}).get(l)
        if antes != x:
            out.append(f"  localización {l}: {'nueva' if not antes else 'cambia'} · título {x['title']!r}")
    for l, x in (actual.get("localizations") or {}).items():
        if l not in loc:
            out.append(f"  localización {l}: se quita · título {x.get('title')!r}")
    return out


def ordenar_listas(yt, listas: dict, videos: dict, aplicar: bool, HttpError, retirados: set[str] = frozenset()) -> int:
    """Cada lista de reproducción, en el orden del catálogo: lo que falta se agrega en su lugar y lo que
    está en otro lugar se mueve. Lo que la lista tiene y el catálogo no —un video viejo— queda al final
    y se nombra; no se quita. Cada movimiento o inserción cuesta 50 unidades de la cuota."""
    fallas = 0
    propias = None
    for idioma, lista in listas.items():
        if not lista.get("id"):
            # Sin identificador en videos.json, la lista es la del canal que más videos de este idioma tiene.
            if propias is None:
                propias = {}
                for pl in yt.playlists().list(mine=True, part="snippet", maxResults=50).execute().get("items", []):
                    vids = [x["snippet"]["resourceId"]["videoId"] for x in yt.playlistItems().list(
                        playlistId=pl["id"], part="snippet", maxResults=50).execute().get("items", [])]
                    propias[pl["id"]] = (pl["snippet"]["title"], set(vids))
            mejor = max(propias.items(), key=lambda kv: len(kv[1][1] & set(lista["videos"])), default=None)
            if not mejor or not mejor[1][1] & set(lista["videos"]):
                print(f"\nLista en {idioma}: el canal no tiene una lista con estos videos; no se ordena")
                continue
            lista = {**lista, "id": mejor[0]}
            print(f"\nLista en {idioma}: «{mejor[1][0]}» ({mejor[0]}), la que tiene {len(mejor[1][1] & set(lista['videos']))} de sus videos")
        items, token = [], None
        while True:
            r = yt.playlistItems().list(playlistId=lista["id"], part="snippet", maxResults=50, pageToken=token).execute()
            items += r.get("items", [])
            token = r.get("nextPageToken")
            if not token:
                break
        actual = [x["snippet"]["resourceId"]["videoId"] for x in items]
        de = {x["snippet"]["resourceId"]["videoId"]: x for x in items}
        deseado = lista["videos"]
        # Un video retirado sale de la lista; uno que no está en el catálogo ni en retirados.json, se nombra y se deja.
        for vid in [v for v in actual if v in retirados]:
            print(f"\n− Lista en {idioma}: {vid} es un video retirado: sale de la lista")
            if aplicar:
                try:
                    yt.playlistItems().delete(id=de[vid]["id"]).execute()
                except HttpError as e:
                    print(f"     ✗ {e}")
                    fallas += 1
                    continue
            actual = [v for v in actual if v != vid]
        sobran = [v for v in actual if v not in deseado]
        if actual[:len(deseado)] == deseado:
            print(f"\n= Lista en {idioma}: en orden" + (f" · al final, fuera del catálogo: {', '.join(sobran)}" if sobran else ""))
            continue
        print(f"\n~ Lista en {idioma}:")
        for pos, vid in enumerate(deseado):
            nombre = videos.get(vid, {}).get("video", vid)
            if vid in de:
                if actual.index(vid) == pos:
                    continue
                print(f"  {pos + 1:>2}. {nombre} ({vid}): se mueve desde el lugar {actual.index(vid) + 1}")
                cuerpo = {"id": de[vid]["id"], "snippet": {"playlistId": lista["id"], "position": pos,
                                                           "resourceId": {"kind": "youtube#video", "videoId": vid}}}
                hacer = lambda c=cuerpo: yt.playlistItems().update(part="snippet", body=c).execute()  # noqa: E731
            else:
                print(f"  {pos + 1:>2}. {nombre} ({vid}): se agrega")
                cuerpo = {"snippet": {"playlistId": lista["id"], "position": pos, "resourceId": {"kind": "youtube#video", "videoId": vid}}}
                hacer = lambda c=cuerpo: yt.playlistItems().insert(part="snippet", body=c).execute()  # noqa: E731
            actual = [v for v in actual if v != vid]
            actual.insert(pos, vid)
            if aplicar:
                try:
                    r = hacer()
                    de[vid] = r
                except HttpError as e:
                    print(f"     ✗ {e}")
                    fallas += 1
        if sobran:
            print(f"  al final, fuera del catálogo (no se quitan): {', '.join(sobran)}")
    return fallas


def retirar(yt, aplicar: bool, borrar: bool, HttpError) -> int:
    """Cada video de retirados.json, en privado; con --borrar y el identificador escrito en la terminal,
    borrado. Devuelve las fallas."""
    lista = json.loads(RETIRADOS.read_text(encoding="utf-8"))["videos"] if RETIRADOS.exists() else []
    if not lista:
        return 0
    ids = [x["id"] for x in lista]
    publicados = {x["id"]: x for x in yt.videos().list(id=",".join(ids), part="status,snippet").execute().get("items", [])}
    fallas = 0
    print()
    for x in lista:
        i, v = x["id"], publicados.get(x["id"])
        if not v:
            print(f"= {i}: ya no está en el canal")
            continue
        titulo, estado = v["snippet"]["title"], v["status"]["privacyStatus"]
        if borrar:
            print(f"✗ {i} «{titulo}»: se borra para siempre · {x.get('motivo', '')}")
            if not aplicar:
                continue
            if not sys.stdin.isatty() or input(f"  Para borrarlo, escribe su identificador ({i}): ").strip() != i:
                print("  no se borró")
                continue
            try:
                yt.videos().delete(id=i).execute()
                print("  borrado")
            except HttpError as e:
                print(f"  ✗ no se borró: {e}")
                fallas += 1
            continue
        if estado == "private":
            print(f"= {i} «{titulo}»: ya es privado")
            continue
        print(f"~ {i} «{titulo}»: pasa de {estado} a privado · {x.get('motivo', '')}")
        if aplicar:
            try:
                # Solo los campos que se escriben; los demás de status los pone YouTube.
                escribibles = {k: v["status"][k] for k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids",
                                                           "containsSyntheticMedia") if k in v["status"]}
                yt.videos().update(part="status", body={"id": i, "status": {**escribibles, "privacyStatus": "private"}}).execute()
                print("  privado")
            except HttpError as e:
                print(f"  ✗ no cambió: {e}")
                fallas += 1
    return fallas


def _escribir(ruta: Path, datos: dict) -> None:
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def subir(yt, carpetas: list[Path], aplicar: bool, privacidad: str, MediaFileUpload, HttpError) -> tuple[list[str], int]:
    """Los videos de por_subir.json que todavía no están en el canal. Cada uno sube con la descripción que le
    da scripts/youtube.py; su identificador se anota en videos.json en cuanto YouTube lo devuelve, así que un
    corte a mitad de camino no vuelve a subir lo que ya subió. El de inglés sube solo si el de español ya
está en el canal: el gemelo en inglés cuelga del español en videos.json. Devuelve (identificadores, fallas)."""
    sys.path.insert(0, str(RAIZ / "scripts"))
    import youtube as Y

    pend = json.loads(POR_SUBIR.read_text(encoding="utf-8")) if POR_SUBIR.exists() else {"videos": []}
    if not pend["videos"]:
        print("Nada por subir: por_subir.json está vacío")
        return [], 0
    reg = json.loads(REGISTRO.read_text(encoding="utf-8"))
    # La categoría de los demás videos del canal: la del de Criterio.
    cat = yt.videos().list(id=reg["criterio"]["id"], part="snippet").execute()["items"][0]["snippet"]["categoryId"]
    subidos, fallas = [], 0
    quedan = []
    for p in pend["videos"]:
        s, tipo = p["familia"], p["tipo"]
        # El video del alcance es de Criterio, no de una familia: va en su propia clave de videos.json.
        alcance = tipo == "alcance"
        # El video educativo del AI-Native SDLC Playbook, como el del alcance, va en su propia clave.
        propio = tipo in ("alcance", "ciclo")
        actual = (reg.get(tipo) if propio else reg["familias"].setdefault(s, {}).get(tipo)) or {}
        hecho = {"es": actual.get("id"), "en": (actual.get("en") or {}).get("id")}
        for idioma in ("es", "en"):
            x = p.get(idioma)
            if not x or hecho[idioma]:
                continue
            if idioma == "en" and not hecho["es"] and aplicar:
                print(f"· {s}/{tipo}/en: espera a que suba el de español")
                continue
            archivo = next((c / x["archivo"] for c in carpetas if (c / x["archivo"]).is_file()), None)
            if not archivo:
                print(f"✗ {s}/{tipo}/{idioma}: no está {x['archivo']} en {', '.join(str(c) for c in carpetas)}")
                fallas += 1
                continue
            v = {k: x[k] for k in ("titulo", "transcripcion", "duracion")}
            if alcance:
                meta = Y.de_alcance(v, Y.publicadas(), idioma, None)
            elif tipo == "ciclo":
                meta = Y.de_ciclo(v, idioma, None)
            elif tipo == "presentacion":
                meta = Y.presentacion(s, v, reg["familias"][s].get("uso"), idioma, None)
            else:
                meta = Y.de_uso(s, v, reg["familias"][s].get("presentacion"), idioma, None)
            cuerpo = {"snippet": {"title": meta[idioma]["title"], "description": meta[idioma]["description"], "tags": meta["tags"],
                                  "categoryId": cat, "defaultLanguage": idioma, "defaultAudioLanguage": idioma},
                      "localizations": {l: {"title": meta[l]["title"], "description": meta[l]["description"]} for l in meta["localizaciones"]},
                      "status": {"privacyStatus": privacidad, "selfDeclaredMadeForKids": False}}
            print(f"↑ {s}/{tipo}/{idioma}: {archivo.name} · «{cuerpo['snippet']['title']}» · {privacidad}")
            if not aplicar:
                continue
            try:
                pedido = yt.videos().insert(part="snippet,status,localizations", body=cuerpo,
                                            media_body=MediaFileUpload(str(archivo), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True))
                r = None
                while r is None:
                    estado, r = pedido.next_chunk()
                    if estado:
                        print(f"  {int(estado.progress() * 100)} %")
            except HttpError as e:
                print(f"  ✗ no se subió: {e}")
                fallas += 1
                continue
            vid = r["id"]
            print(f"  subido: https://youtu.be/{vid}")
            subidos.append(vid)
            hecho[idioma] = vid
            # El identificador se anota ya: si algo falla después, este video no se sube otra vez.
            nuevo = {"id": vid, **v}
            if idioma == "es":
                actual = {**nuevo, **({"en": actual["en"]} if actual.get("en") else {})}
            else:
                actual = {**actual, "en": nuevo}
            if propio:
                reg[tipo] = actual
            else:
                reg["familias"][s][tipo] = actual
            _escribir(REGISTRO, reg)
        if not all(hecho[i] for i in ("es", "en") if p.get(i)):
            quedan.append(p)
    if aplicar:
        _escribir(POR_SUBIR, {**pend, "videos": quedan})
    return subidos, fallas


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


def al_dia(portal: Path | None) -> None:
    """Después de subir: el catálogo con los identificadores nuevos, y el portal si se dijo dónde está."""
    subprocess.run([sys.executable, str(RAIZ / "scripts" / "youtube.py")], check=True)
    if portal:
        subprocess.run(["node", "scripts/criterio-videos.mjs", str(RAIZ)], cwd=portal, check=True)


def commit(portal: Path | None, subidos: list[str]) -> None:
    msg = "Videos de YouTube: " + ", ".join(subidos)
    for repo, rutas in ((RAIZ, ["docs/video"]), (portal, ["lib/criterioVideos.ts"])):
        if not repo:
            continue
        _git(repo, "add", *rutas)
        if _git(repo, "diff", "--cached", "--name-only").strip():
            _git(repo, "commit", "-q", "-m", msg)
            print(f"  commit en {repo}: {msg}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--secreto", type=Path, required=True, help="client_secret.json de la aplicación de escritorio")
    ap.add_argument("--aplicar", action="store_true", help="sube los cambios; sin esto solo los muestra")
    ap.add_argument("--solo", action="append", default=[], help="el identificador de un video (se puede repetir)")
    ap.add_argument("--subir", action="store_true", help="sube antes los videos de por_subir.json")
    ap.add_argument("--videos", type=Path, action="append", default=[], help="dónde están los .mp4 por subir (se puede repetir)")
    ap.add_argument("--privacidad", default="public", choices=["public", "unlisted", "private"])
    ap.add_argument("--portal", type=Path, help="el repositorio del portal: regenera allí lib/criterioVideos.ts")
    ap.add_argument("--borrar", action="store_true", help="borra para siempre los videos de retirados.json, uno por uno, si escribes su identificador")
    a = ap.parse_args()

    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    yt = build("youtube", "v3", credentials=credenciales(a.secreto))
    fallas_subida = 0
    if a.subir:
        carpetas = [c.expanduser().resolve() for c in a.videos] or [AQUI / "youtube", RAIZ / ".pruebas" / "videos" / "youtube"]
        nuevos, fallas_subida = subir(yt, carpetas, a.aplicar, a.privacidad, MediaFileUpload, HttpError)
        if not a.aplicar:
            print("\nNada se subió: agrega --aplicar para subirlos.")
            return 1 if fallas_subida else 0
        portal = a.portal.expanduser().resolve() if a.portal else None
        if nuevos:
            al_dia(portal)
            commit(portal, nuevos)
        print(f"\n{len(nuevos)} video(s) subidos" + (f" · {fallas_subida} con error" if fallas_subida else "") + "\n")

    cat = json.loads(CATALOGO.read_text(encoding="utf-8"))
    videos = {i: v for i, v in cat["videos"].items() if not a.solo or i in a.solo}
    publicados = {}
    ids = list(videos)
    for k in range(0, len(ids), 50):
        r = yt.videos().list(id=",".join(ids[k:k + 50]), part="snippet,localizations").execute()
        publicados.update({x["id"]: x for x in r.get("items", [])})

    cambian, fallas = 0, 0
    for i, v in videos.items():
        if i not in publicados:
            print(f"✗ {i} ({v['video']}): no está en el canal o la cuenta no es su dueña")
            fallas += 1
            continue
        sn, loc = deseado(publicados[i], v, v["idioma"], v["localizaciones"])
        d = diferencias(publicados[i], sn, loc)
        if not d:
            print(f"= {i} ({v['video']}): al día")
            continue
        cambian += 1
        print(f"~ {i} ({v['video']}):\n" + "\n".join(d))
        if a.aplicar:
            try:
                yt.videos().update(part="snippet,localizations", body={"id": i, "snippet": sn, "localizations": loc}).execute()
                print("  subido")
            except HttpError as e:
                print(f"  ✗ no se subió: {e}")
                fallas += 1
    print(f"\n{cambian} de {len(videos)} cambian" + ("" if a.aplicar else " · nada se subió: agrega --aplicar para subirlos")
          + (f" · {fallas} con error" if fallas else ""))
    if not a.solo:
        retirados = {x["id"] for x in json.loads(RETIRADOS.read_text(encoding="utf-8"))["videos"]} if RETIRADOS.exists() else set()
        fallas += ordenar_listas(yt, cat.get("listas") or {}, cat["videos"], a.aplicar, HttpError, retirados)
        fallas += retirar(yt, a.aplicar, a.borrar, HttpError)
    return 1 if fallas or fallas_subida else 0


if __name__ == "__main__":
    sys.exit(main())
