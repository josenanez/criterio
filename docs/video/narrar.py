#!/usr/bin/env python3
"""La versión narrada de un video de YouTube, para quien no lo ve: una voz describe cada escena.

    python3 docs/video/narrar.py voz criterio-cto-youtube-es --modelo <voz.onnx>
    PORTAL=<portal> FAMILIAS=cto PIEZAS=youtube IDIOMAS=es npm run grabar      (en docs/video)
    python3 docs/video/narrar.py mezclar criterio-cto-youtube-es

**El guion** de cada video está en narracion/<video>.json: una lista con lo que dice la voz en cada escena,
en el orden de las escenas del video. Describe lo que se ve —el hallazgo, las áreas, los países, las cifras
de la evidencia, lo que encontró cada agente y cómo se instala—, con las mismas cifras que el video muestra:
cuando el video cambia, el guion se revisa contra su transcripción. Los comandos de la instalación no se
deletrean: están escritos en la descripción del video, donde un lector de pantalla los lee.

**La voz** (`voz`) la sintetiza Piper (código abierto, en este equipo, sin servicio externo) con el modelo
que se le da; queda en narracion/audio/<video>/, que no se versiona, con `duras.json`: cuánto dura como
mínimo cada escena para que su voz quepa, con un respiro antes y después. grabar.mjs lee ese archivo,
alarga las escenas que lo necesitan —lo que se anima no cambia; la escena se queda quieta hasta que la voz
termina— y anota dónde empieza cada una (`inicios.json`).

**La mezcla** (`mezclar`) pone la voz de cada escena en su inicio y la junta con el video grabado:
youtube/<video>-narrado.mp4, con el audio normalizado a −16 LUFS, lo que pide YouTube.

    pip install piper-tts
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GUIONES = AQUI / "narracion"
AUDIO = GUIONES / "audio"
YOUTUBE = AQUI / "youtube"
ANTES, DESPUES = 0.6, 1.0      # el respiro antes de que hable la voz y después de que termina, en segundos


def guion(video: str) -> list[str]:
    return json.loads((GUIONES / f"{video}.json").read_text(encoding="utf-8"))["escenas"]


def duracion(f: Path) -> float:
    with wave.open(str(f)) as w:
        return w.getnframes() / w.getframerate()


def compactar(f: Path, pausa: float = 0.35, umbral: int = 400) -> None:
    """Algunas voces dejan silencios largos entre frases: ninguno pasa de `pausa` segundos, y la voz empieza
    y termina sin silencio."""
    import array

    with wave.open(str(f)) as w:
        params, tasa = w.getparams(), w.getframerate()
        a = array.array("h", w.readframes(w.getnframes()))
    ventana = tasa // 50                                   # 20 ms
    tramos = [a[i:i + ventana] for i in range(0, len(a), ventana)]
    callado = [max((abs(x) for x in t), default=0) < umbral for t in tramos]
    maximo = int(pausa * 50)
    out, seguidos = array.array("h"), 0
    for t, c in zip(tramos, callado):
        seguidos = seguidos + 1 if c else 0
        if not c or seguidos <= maximo:
            out.extend(t)
    # Sin silencio al principio ni al final.
    i0 = next((i for i, x in enumerate(out) if abs(x) >= umbral), 0)
    i1 = len(out) - next((i for i, x in enumerate(reversed(out)) if abs(x) >= umbral), 0)
    with wave.open(str(f), "wb") as w:
        w.setparams(params)
        w.writeframes(out[max(0, i0 - ventana):min(len(out), i1 + ventana)].tobytes())


def voz(video: str, modelo: Path, ritmo: float = 1.0) -> int:
    from piper import PiperVoice, SynthesisConfig

    v = PiperVoice.load(str(modelo))
    config = SynthesisConfig(length_scale=ritmo)
    dest = AUDIO / video
    dest.mkdir(parents=True, exist_ok=True)
    duras = []
    for i, texto in enumerate(guion(video)):
        f = dest / f"{i:02d}.wav"
        with wave.open(str(f), "wb") as w:
            v.synthesize_wav(texto, w, syn_config=config)
        compactar(f)
        duras.append(round(ANTES + duracion(f) + DESPUES, 2))
        print(f"  escena {i + 1}: {duracion(f):5.1f} s de voz")
    (dest / "duras.json").write_text(json.dumps({"modelo": modelo.name, "duras": duras}), encoding="utf-8")
    print(f"{video}: {len(duras)} escenas, {sum(duras):.1f} s de escena como mínimo")
    return 0


def mezclar(video: str) -> int:
    dest = AUDIO / video
    inicios = json.loads((dest / "inicios.json").read_text(encoding="utf-8"))["inicios"]
    voces = sorted(dest.glob("[0-9][0-9].wav"))
    if len(voces) != len(inicios) - 1:
        print(f"el video tiene {len(inicios) - 1} escenas y el guion {len(voces)}: revisa el guion contra el video")
        return 1
    with wave.open(str(voces[0])) as w:
        tasa, ancho, canales = w.getframerate(), w.getsampwidth(), w.getnchannels()
    total = int(inicios[-1] * tasa)
    pista = bytearray(total * ancho * canales)
    for i, f in enumerate(voces):
        with wave.open(str(f)) as w:
            datos = w.readframes(w.getnframes())
        desde = int((inicios[i] + ANTES) * tasa) * ancho * canales
        fin = min(len(pista), desde + len(datos))
        pista[desde:fin] = datos[: fin - desde]
    with wave.open(str(dest / "pista.wav"), "wb") as w:
        w.setnchannels(canales)
        w.setsampwidth(ancho)
        w.setframerate(tasa)
        w.writeframes(bytes(pista))
    salida = YOUTUBE / f"{video}-narrado.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(YOUTUBE / f"{video}.mp4"), "-i", str(dest / "pista.wav"),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
                        "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest", "-movflags", "+faststart", str(salida)])
    if r.returncode:
        return r.returncode
    print(f"{salida.relative_to(AQUI)}: {inicios[-1]:.1f} s, {len(voces)} escenas narradas")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="accion", required=True)
    a = sub.add_parser("voz")
    a.add_argument("video")
    a.add_argument("--modelo", type=Path, required=True, help="el modelo de Piper (.onnx, con su .onnx.json al lado)")
    a.add_argument("--ritmo", type=float, default=1.0, help="más bajo, más rápido: 0,9 habla un 10 %% más rápido")
    b = sub.add_parser("mezclar")
    b.add_argument("video")
    x = ap.parse_args()
    return voz(x.video, x.modelo, x.ritmo) if x.accion == "voz" else mezclar(x.video)


if __name__ == "__main__":
    sys.exit(main())
