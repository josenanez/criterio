#!/usr/bin/env python3
"""Rostrum en inglés: recorre la demostración en inglés y dice qué texto de Rostrum quedó sin traducir.

    python3 tests/criterio-server/idioma_rostrum.py                   # la puerta: sale con 1 si algo falta
    python3 tests/criterio-server/idioma_rostrum.py --faltan f.json   # además, deja lo que falta en un archivo

Lo que escribió un agente —un reporte, una señal en su informe, el nombre de una entidad— va en el idioma de
su configuración y no se traduce al servirlo: es evidencia. Lo demás es de Rostrum, y en inglés no puede quedar
nada en español. Para saber qué es de quién, la puerta junta todo el texto de la carpeta de la demostración:
un texto que está ahí lo escribió un agente; uno que no está, lo escribió Rostrum. La demostración se recorre
dos veces: llena —con dos cortes de la PMO y cuatro peticiones— y vacía, para las páginas de lo que todavía no hay.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SCRIPTS = RAIZ / 'plugins/criterio-server/scripts'
TOPE = int(os.environ.get('TOPE_PAGINAS', '3000'))
ATRIBUTOS = ('title', 'aria-label', 'placeholder', 'alt')


class Textos(HTMLParser):
    """Los textos de una página: cada nodo de texto, el título y los atributos que se leen en voz alta."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.textos, self.enlaces, self._fuera = [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self._fuera += 1
        d = dict(attrs)
        for a in ATRIBUTOS:
            if d.get(a):
                self.textos.append(d[a])
        if tag == 'input' and d.get('type') in ('submit', 'button') and d.get('value'):
            self.textos.append(d['value'])
        if tag == 'a' and d.get('href'):
            self.enlaces.append(d['href'])

    def handle_comment(self, data):
        # Lo que escribió un agente, marcado por Rostrum: no es suyo y no se traduce.
        if data == 'agente':
            self._fuera += 1
        elif data == '/agente':
            self._fuera = max(0, self._fuera - 1)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self._fuera = max(0, self._fuera - 1)

    def handle_data(self, data):
        if not self._fuera and data.strip():
            self.textos.append(data)


def espacio(t: str) -> str:
    return re.sub(r'\s+', ' ', t).strip()


def corpus(carpeta: Path) -> str:
    """Todo el texto que dejaron los agentes en la carpeta: lo que esté aquí no es de Rostrum. Las páginas
    HTML del informe de la PMO no cuentan: comparten con Rostrum el salto al contenido y el pie."""
    partes = []
    for p in carpeta.rglob('*'):
        if p.is_file() and p.suffix.lower() in ('.json', '.md', '.csv', '.txt', '.jsonl'):
            try:
                t = p.read_text(encoding='utf-8')
            except (UnicodeDecodeError, OSError):
                continue
            if p.suffix.lower() in ('.json', '.jsonl') and '\\u' in t:
                t = t.encode().decode('unicode_escape', 'ignore')
            partes.append(espacio(html.unescape(re.sub(r'<[^>]+>', ' ', t))))
    return '\n'.join(partes)


SIN_LETRAS = re.compile(r'^[\W\d_]*$')
# Las palabras que unen una frase: un nodo hecho solo de ellas («, de », « y ») es de Rostrum aunque la carpeta
# las tenga, porque une partes de una frase suya.
UNION = {'de', 'del', 'y', 'o', 'el', 'la', 'los', 'las', 'en', 'con', 'por', 'para', 'al', 'a', 'un', 'una', 'que',
         'se', 'su', 'sus', 'es', 'lo', 'sobre', 'desde', 'hasta', 'entre', 'sin', 'ni', 'e', 'u'}


def de_rostrum(t: str, datos: str) -> bool:
    """Un texto es de Rostrum si tiene letras y no lo dejó un agente en su carpeta."""
    t = espacio(t).strip('…').strip().strip(',;:').strip()
    if SIN_LETRAS.match(t):
        return False
    palabras = re.findall(r'[a-záéíóúñü]+', t.lower())
    if palabras and not t[:1].isupper() and all(w in UNION for w in palabras) \
            and re.sub(r'[\W\d_]', '', t.lower()) == ''.join(palabras):
        return True
    if len(t) < 2:
        return False
    return t not in datos


def puerto_libre() -> int:
    s = socket.socket()
    s.bind(('127.0.0.1', 0))
    p = s.getsockname()[1]
    s.close()
    return p


def recorrer(base: str, lengua: str) -> dict:
    """Cada página enlazada desde la portada, más las que no se enlazan (un error, una búsqueda, un corte)."""
    vistas, cola, textos = set(), ['/?l=' + lengua, '/no-existe', '/buscar?q=riesgo', '/buscar?q=zzzz',
                                   '/corte', '/cambios?desde=2020-01-01', '/direccion?l=' + lengua], {}
    galleta = None
    while cola and len(vistas) < TOPE:
        clave = cola.pop(0).split('#')[0]
        if clave in vistas:
            continue
        vistas.add(clave)
        pet = urllib.request.Request(base + clave, headers={'Cookie': galleta} if galleta else {})
        r = None
        try:
            r = urllib.request.urlopen(pet)
            cuerpo, tipo, g = r.read(), r.headers.get('Content-Type', ''), r.headers.get('Set-Cookie')
        except urllib.error.HTTPError as err:
            cuerpo, tipo, g, r = err.read(), err.headers.get('Content-Type', ''), None, err
        if g:
            galleta = g.split(';')[0]
        if 'text/html' not in tipo:
            continue
        texto = cuerpo.decode('utf-8', 'replace')
        # Una página del informe de la PMO o de una corrida del arnés es de su agente: de Rostrum, solo el menú.
        final = urllib.parse.urlparse(r.geturl() if hasattr(r, 'geturl') else clave).path
        if final.endswith('.html') or (final.startswith('/corrida/') and final.count('/') == 3):
            texto = ''.join(re.findall(r'<header class="lado">.*?</header>|<p class="idioma">.*?</p>', texto, re.S)) + \
                ''.join(re.findall(r'<a [^>]*href="[^"]*"', texto))
        p = Textos()
        p.feed(texto)
        for t in p.textos:
            textos.setdefault(espacio(t), clave)
        for h in p.enlaces:
            u = urllib.parse.urlparse(h)
            if u.scheme or u.netloc or not u.path.startswith('/'):
                continue
            # El enlace al otro idioma cambiaría la galleta: no se sigue.
            if any(k == 'l' and v != lengua for k, v in urllib.parse.parse_qsl(u.query)):
                continue
            nueva = u.path + (('?' + u.query) if u.query else '')
            if nueva not in vistas:
                cola.append(nueva)
    return {'paginas': len(vistas), 'textos': textos}


def nombres(carpeta: Path) -> tuple:
    """Las entradas del mapa y la organización, para que los nombres propios vayan como {0} en el molde."""
    cfg = json.loads((carpeta / '.criterio/rostrum/config.json').read_text(encoding='utf-8'))
    return cfg.get('entradas') or [], (cfg.get('organization') or {}).get('name') or ''


def demostracion(tmp: Path, vacia: bool = False) -> Path:
    """La demostración; `vacia`, la misma sin nada corrido —ni estado, ni informe— y midiendo el consumo:
    así se recorren también las páginas de lo que todavía no hay."""
    zipfile.ZipFile(RAIZ / 'plugins/criterio-server/demo/criterio-demo.zip').extractall(tmp)
    carpeta = tmp / 'criterio-demo'
    if not vacia:
        # Dos cortes de la PMO con un campo distinto, para que también se recorra «qué cambió entre dos cortes».
        snaps = carpeta / 'estado-portafolio/snapshots'
        snaps.mkdir(parents=True, exist_ok=True)
        for fecha, fin in (('2026-08-31', '2026-06-30'), ('2026-09-07', '2026-09-30')):
            (snaps / f'{fecha}.json').write_text(json.dumps(
                {'projects': {'PRY-001': {'declared.status': 'verde', 'plan.end_date': fin}}}), encoding='utf-8')
    else:
        for d in list(carpeta.glob('estado-*')) + [carpeta / 'reportes-portafolio']:
            shutil.rmtree(d, ignore_errors=True)
        cfg = carpeta / '.criterio/rostrum/config.json'
        c = json.loads(cfg.read_text(encoding='utf-8'))
        c['consumo'] = {'sesiones': True}
        cfg.write_text(json.dumps(c, ensure_ascii=False), encoding='utf-8')
    return carpeta


def peticiones(base: str, lengua: str) -> dict:
    """Las respuestas a una petición: la recibida, la decisión, la de un agente que no está y la demasiado larga."""
    textos = {}
    casos = [{'para': 'finanzas/900123456-banco-andino', 'asunto': 'explicar', 'de': 'Prueba', 'proyecto': 'PRY-001', 'texto': 'Una prueba'},
             {'para': 'finanzas/900123456-banco-andino', 'asunto': 'decidir', 'de': 'Prueba', 'proyecto': 'PRY-001', 'texto': 'Acepto el riesgo'},
             {'para': 'nadie/aqui', 'asunto': 'otra', 'de': 'Prueba', 'texto': 'Hola'},
             {'para': 'finanzas/900123456-banco-andino', 'asunto': 'otra', 'de': 'Prueba', 'texto': 'x' * 20000}]
    for c in casos:
        pet = urllib.request.Request(base + '/peticion', data=urllib.parse.urlencode(c).encode(),
                                     headers={'Cookie': f'rostrum_l={lengua}'})
        try:
            cuerpo = urllib.request.urlopen(pet).read()
        except urllib.error.HTTPError as err:
            cuerpo = err.read()
        p = Textos()
        p.feed(cuerpo.decode('utf-8', 'replace'))
        for t in p.textos:
            textos.setdefault(espacio(t), 'POST /peticion')
    return textos


def levantar(carpeta: Path):
    puerto = puerto_libre()
    proc = subprocess.Popen([sys.executable, str(SCRIPTS / 'servidor.py'), '--mapa',
                             str(carpeta / '.criterio/rostrum/config.json'), '--puerto', str(puerto)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f'http://127.0.0.1:{puerto}'
    for _ in range(100):
        try:
            urllib.request.urlopen(base + '/estado.json')
            break
        except (urllib.error.URLError, ConnectionError):
            time.sleep(0.1)
    return proc, base


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--faltan', type=Path, help='deja aquí, en JSON, cada texto sin traducir con una página donde sale')
    ap.add_argument('--lengua', default='en')
    a = ap.parse_args()
    r = {'paginas': 0, 'textos': {}}
    datos = ''
    for vacia in (False, True):
        with tempfile.TemporaryDirectory() as t:
            carpeta = demostracion(Path(t), vacia)
            datos += corpus(carpeta)
            # Lo que escribe quien deja una petición es suyo: también es «de un agente» para la puerta.
            datos += '\nPrueba\nUna prueba\nAcepto el riesgo\nHola\n'
            proc, base = levantar(carpeta)
            try:
                pet = peticiones(base, a.lengua) if not vacia else {}
                una = recorrer(base, a.lengua)
                r['entradas'], r['org'] = nombres(carpeta)
            finally:
                proc.terminate()
        r['paginas'] += una['paginas']
        for k, v in list(pet.items()) + list(una['textos'].items()):
            r['textos'].setdefault(k, v)
    sys.path.insert(0, str(SCRIPTS))
    import servidor  # noqa: E402  el catálogo y lo que ya es inglés
    servidor.Manejador.entradas, servidor.Manejador.organizacion = r['entradas'], r['org']

    def falta(t: str) -> list:
        """Las partes de Rostrum que quedaron sin traducir en un texto de la página en inglés."""
        t = espacio(t)
        if not de_rostrum(t, datos) or not servidor.sin_traducir(t):
            return []
        pd = servidor.partes_de(t)
        if pd:
            # Una línea armada: cada parte por su lado. Una lista —columnas, señales— va entera si le falta algo,
            # porque en inglés se traduce elemento por elemento solo cuando todos tienen el suyo.
            por_parte = [falta(x) for x in pd[1]]
            if pd[0] in (', ', '; ') and any(por_parte):
                return [t]
            if any(not f for f in por_parte):
                return [y for f in por_parte for y in f]
            return [t]
        cuenta = re.match(r'^(.*\S) \(\d+\)$', t)
        return falta(cuenta.group(1)) if cuenta else [t]

    faltan = {}
    for t, u in r['textos'].items():
        for x in falta(t):
            faltan.setdefault(x, u)
    if a.faltan:
        a.faltan.write_text(json.dumps(faltan, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Rostrum en inglés: {r["paginas"]} páginas recorridas, {len(r["textos"])} textos distintos, '
          f'{len(faltan)} de Rostrum sin traducir')
    for t, u in list(faltan.items())[:25]:
        print(f'  · {t[:110]}  ({u})')
    return 1 if faltan else 0


if __name__ == '__main__':
    sys.exit(main())
