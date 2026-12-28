#!/usr/bin/env python3
"""Criterio — Rostrum, el servidor de todas las familias.

    python3 servidor.py --mapa <carpeta>/.criterio/rostrum/config.json [--puerto 8787]
                        [--host 127.0.0.1] [--abierto]
    python3 servidor.py --informe <carpeta> --estado <estado>      solo la familia PMO
    python3 servidor.py --selftest

Sirve lo que los agentes ya escribieron —el informe de la PMO, los reportes de Clara, Tomás,
Fidel y Constanza, la historia de las corridas— y recibe peticiones para cualquiera de ellos.
Qué agentes hay y dónde está cada estado lo dice el mapa que deja `server-setup` (`mapa.py`);
qué es cada agente, `agentes.json`, que escribe `scripts/familias.py` desde las familias. El
servidor no lleva ningún agente escrito a mano (ADR 0010). Librería estándar, sin dependencias.

**Rostrum no calcula nada y no escribe ninguna ficha.** Es una proyección: lo
que muestra ya estaba escrito en disco antes de que alguien abriera el navegador.
Esa es la razón de que exista como pieza aparte y no como un modo del agente. Un
servidor que calculara al vuelo tendría que leer documentos, y entonces dos
personas abriendo la misma página verían dos portafolios distintos.

Lo único que escribe es la cola de peticiones, en `<estado>/peticiones/` del agente al que
va dirigida. El agente la lee cuando despierta. Nadie del otro lado de la
pantalla puede tocar un dato del portafolio: **el camino de escritura hacia la
ficha no existe en este archivo.**

## Sobre el acceso

**Rostrum no autentica a nadie, y es deliberado.** Un servidor de cien
líneas sobre la librería estándar no va a autenticar mejor que el proxy que el
banco ya tiene, y prometer que sí es exactamente lo que este plugin no hace.

Por eso escucha solo en `127.0.0.1` salvo que se le pase `--abierto`, y cuando se
le pasa lo dice en voz alta. Publicarlo se hace como se publica cualquier cosa
adentro: detrás de lo que la organización ya usa para eso.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import informe  # la paleta y la página son suyas; aquí no se vuelven a escribir
import consumo  # los tokens de cada agente, desde las sesiones de Claude Code, solo con un sí
import mapa  # qué agentes hay en la carpeta de trabajo y dónde está cada estado
import portafolio  # la historia la lee él; Rostrum no calcula nada y no escribe nada
import rastro  # la página de una corrida es del arnés
import robots  # todos los de las familias, con los mismos trazos que los README y el portal

TOPE_PETICION = 16 * 1024          # una petición es un párrafo, no un adjunto

# Las rutas, declaradas y no solo implícitas en el `if` de abajo. Se declaran porque
# se parecen a comandos —`/decisiones` es una ruta, no un `/comando`— y el verificador
# del repositorio necesita poder distinguirlas sin que nadie le escriba una excepción.
RUTAS = {
    '/': 'el inicio: lo que pide atención hoy, una tarjeta por familia y el formulario de peticiones',
    '/pmo': 'cómo va el portafolio · el informe de la PMO',
    '/decisiones': 'lo que necesita una decisión · para el comité',
    '/proyectos': 'el listado de proyectos',
    '/p/<codigo>': 'el informe de un proyecto, con enlace a su producto',
    '/productos': 'el listado de productos',
    '/producto/<nombre>': 'el informe de un producto, con enlace a sus proyectos',
    '/estado.json': 'de cuándo es el informe y cuántas peticiones hay abiertas',
    '/corridas': 'la historia de todos los agentes · ?agente=, ?que=<comando> y ?caso=<código> para filtrar',
    '/corrida/<agente>/<id>': 'una corrida tal como la dejó el arnés: lo que el agente mostró, con sus cifras',
    '/corrida/<agente>/<caso>/<id>': 'las cifras de una corrida registrada solo por `corrida`',
    '/arrastres': 'lo que se arrastra: señales con varios cortes seguidos y nadie ha decidido',
    '/agente/<agente>': 'qué hace cada agente, función por función, y cada corrida que dejó',
    '/caso/<codigo>': 'todo lo que los agentes han hecho sobre un caso: un proyecto, un producto, un contrato',
    '/familia/<sigla>': 'una familia: cada agente con lo último que escribió y sus reportes',
    '/reporte/<area>/<instancia>/<archivo>': 'un reporte tal como lo escribió el motor del agente',
    '/direccion': 'la dirección: cada área con lo que dejaron sus agentes, en una página que se imprime · ?entidad= y ?l=en',
    '/entidades': 'las entidades y los países del mapa, con las señales de cada área sobre cada una',
    '/cruces': 'lo que cruza: cada caso que miraron agentes de dos o más familias',
    '/vence': 'lo que vence: lo que cada motor dejó con fecha y pendiente, de todas las familias',
    '/consumo': 'los tokens de cada familia y de cada agente: los de esta organización, con un sí, y los de las pruebas',
    '/avance': 'tu avance: las señales abiertas y resueltas, lo que vence, el uso de los agentes y su consumo',
    '/salud': 'para la plataforma que lo corre: si responde, su versión y cuántos agentes ve, sin datos de la organización',
    '/historia/<codigo>': 'la línea de tiempo de un caso: desde cuándo arrastra cada señal',
    '/corte': 'qué cambió campo por campo entre dos cortes · ?a=<fecha>&b=<fecha>',
    '/peticion': 'POST · deja una pregunta escrita para el agente',
    '/peticiones': 'las peticiones de todos los agentes: las abiertas y las respondidas, con su respuesta',
    '/insumos': 'de cuándo son los documentos de cada agente, por carpeta, y cuántos llegaron después de su última corrida',
    '/cambios': 'las señales nuevas y las resueltas entre dos fechas, en todas las familias · ?desde=&hasta=',
    '/buscar': 'buscar en todos los reportes y en el informe de la PMO · ?q=',
}

# Cada ruta amable apunta al archivo que `informe.py` escribió, y **redirige** en vez
# de servirlo en su lugar. La razón: las páginas enlazan entre sí por nombre de
# archivo, porque tienen que funcionar también abiertas desde el disco, comprimidas o
# impresas — el servidor es una proyección, no el dueño. Si `/pmo` sirviera el archivo
# sin redirigir, sus enlaces apuntarían a `/proyectos.html`, que desde `/pmo` no existe.
ALIAS = {
    '/pmo': 'index.html',
    '/decisiones': 'decisiones.html',
    '/proyectos': 'proyectos.html',
    '/productos': 'productos.html',
}
# Del archivo a su ruta amable, para que el árbol marque dónde está el lector.
ALIAS_INVERSO = {v: k for k, v in ALIAS.items()}

# Las claves son las que el agente lee en su `*-wake`; los textos sirven a cualquier familia.
ASUNTOS = {
    'revisar': 'Que revise un caso contra sus documentos (un proyecto, un contrato, un periodo)',
    'explicar': 'Que explique de dónde salió un dato',
    'corregir': 'Que algo de lo publicado no coincide con lo que sé',
    'decidir': 'Que registre una decisión que tomé (acepto, apruebo o asumo algo, con su plazo)',
    'otra': 'Otra cosa',
}
# En una tabla, el asunto en dos palabras.
ASUNTO_CORTO = {'revisar': 'Revisar un caso', 'explicar': 'Explicar un dato', 'corregir': 'No coincide',
                'decidir': 'Una decisión', 'otra': 'Otra cosa'}

EXTRA = f"""
.num{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
caption{{text-align:left;font-weight:600;padding:0 0 8px}}
tr.total td{{border-top:1px solid {informe.FILETE}}}
code.cmd.largo{{overflow-wrap:anywhere;white-space:normal}}
@media (max-width:640px){{table.apila td.num{{text-align:left}} table.apila caption{{display:block;width:100%}}}}
.con-arbol{{display:grid;grid-template-columns:320px minmax(0,1fr);min-height:100vh}}
.lado{{position:sticky;top:0;max-height:100vh;overflow-y:auto;box-sizing:border-box;
  background:{informe.PANEL_ALTO};border-right:1px solid {informe.FILETE}}}
.arbol{{padding:6px 22px 40px 26px;font-size:1rem;line-height:1.45}}
.marca{{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:12px;align-items:center;
  padding:26px 22px 14px 22px;border:0;color:{informe.TINTA};text-decoration:none}}
.marca .simbolo{{grid-row:1 / span 3;width:40px;height:40px}}
.marca .m1{{font-size:1.45rem;font-weight:600;letter-spacing:-.015em;line-height:1.1}}
.marca .m2{{font-size:.84rem;color:{informe.TINTA};font-style:italic;line-height:1.3}}
.marca .m3{{font-size:.78rem;color:{informe.APAGADO};line-height:1.3}}
.logo{{display:inline-flex;align-items:center;gap:.38em;white-space:nowrap;line-height:1}}
.logo .simbolo{{flex:0 0 auto;width:1.05em;height:1.05em}}
.logo .cr{{font-weight:600;color:{informe.TINTA};letter-spacing:-.01em}}
.logo .sg{{font-weight:600;color:{informe.ORO};letter-spacing:-.01em}}
h1.fam-h1{{margin-bottom:.1em}}
p.fn-h1{{font-size:1.2rem;color:{informe.CUERPO};margin:0 0 1.1em}}
dl.rutas{{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:10px 18px;margin:10px 0 0}}
dl.rutas dt{{font-weight:600;font-size:.9rem;color:{informe.TINTA}}}
dl.rutas dd{{margin:0;min-width:0}}
p.trabaja{{margin:-.2em 0 1.2em;font-size:.95rem}}
p.trabaja .q{{font-weight:600;color:{informe.TINTA};margin-right:.3em}}
p.trabaja a{{white-space:nowrap;margin-left:.6em}}
dl.rutas.raiz{{margin:14px 0 16px}}
code.ruta{{user-select:all;-webkit-user-select:all;overflow-wrap:anywhere;font-size:.9rem}}
.cita.falta{{color:{informe.ERROR}}}
@media (max-width:640px){{dl.rutas{{grid-template-columns:minmax(0,1fr);gap:2px 0}} dl.rutas dd{{margin-bottom:10px}}}}
.arbol .hoy{{margin:0 0 6px;padding-bottom:10px;border-bottom:1px solid {informe.FILETE_SUAVE}}}
.arbol .n.alerta{{background:{informe.ERROR_FONDO};color:{informe.ERROR}}}
details.fam{{margin:.15em 0;border-radius:8px}}
details.fam > summary{{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:10px;
  padding:.45em 0;min-height:24px;font-weight:600;color:{informe.TINTA}}}
details.fam > summary::-webkit-details-marker{{display:none}}
details.fam > summary::after{{content:"+";margin-left:auto;color:{informe.APAGADO};font-weight:400}}
details.fam[open] > summary::after{{content:"−"}}
details.fam > summary:hover{{color:{informe.ORO}}}
details.fam .sig{{flex:0 0 2.9em;font-size:.8rem;letter-spacing:.08em;color:{informe.ORO};font-weight:700}}
details.fam .fn{{font-size:.95rem;line-height:1.3}}
details.fam ul{{margin:0 0 .6em 0;padding-left:calc(2.9em + 10px)}}
details.fam li a{{padding:.22em 0}}
.arbol a.pedir{{display:block;margin:22px 0 0;padding:12px 14px;border:1px solid {informe.ORO};border-radius:8px;
  color:{informe.ORO};font-weight:600;text-align:center}}
.arbol a.pedir:hover{{background:{informe.ORO};color:{informe.CREMA}}}
.arbol a.pedir .d{{display:block;font-weight:400;font-size:.84rem;margin-top:2px}}
.con-arbol > .hoja{{max-width:1080px;margin:0;padding:48px 56px 96px}}
.arbol .g{{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;
  color:{informe.ORO};font-weight:700;margin:1.5em 0 .4em}}
.arbol .g:first-child{{margin-top:0}}
.arbol .n{{display:inline-block;min-width:1.6em;padding:0 .45em;margin-left:.35em;border-radius:1em;
  background:{informe.PANEL};color:{informe.CUERPO};font-size:.82rem;font-weight:600;text-align:center;
  letter-spacing:0;text-transform:none}}
.arbol ul{{list-style:none;margin:0;padding:0}}
.arbol li{{margin:.1em 0}}
.arbol a{{display:block;padding:.28em 0;color:{informe.TINTA};border:0;text-decoration:none}}
.arbol a[aria-current]{{color:{informe.ORO};font-weight:700}}
.arbol a:hover{{color:{informe.ORO}}}
td.exceso{{color:{informe.ERROR};font-weight:700}}
.arbol li a{{font-weight:500}}
.arbol li a .d{{display:block;font-weight:400;font-size:.84rem;color:{informe.APAGADO};line-height:1.3}}
td.nw{{white-space:nowrap}}
.menu-caja,.menu-boton{{display:none}}
.lado .idioma{{margin:0 18px 12px;font-size:14px}}
.lado .idioma a{{display:inline-block;min-width:44px;min-height:44px;padding:12px 14px;box-sizing:border-box;
  line-height:20px;color:{informe.ORO};font-weight:700}}
/* Lo mismo para las corridas que guardó una versión anterior del arnés, que no traen estas reglas. */
.saltar{{position:absolute;left:12px;top:-60px;z-index:10;padding:10px 16px;background:{informe.TINTA};
  color:{informe.CREMA};border:0;border-radius:6px;font-weight:600}}
.saltar:focus{{top:12px}}
main:focus{{outline:none}}
th{{font-size:.78rem}}
.tabla{{max-width:100%;overflow-x:auto}}
@media (max-width:900px){{
  .con-arbol{{display:block}}
  .lado{{position:static;max-height:none;overflow:visible;border-right:0;
    border-bottom:1px solid {informe.FILETE}}}
  /* La casilla del menú se puede alcanzar con el teclado: está, aunque no se vea. */
  .menu-caja{{display:block;position:absolute;opacity:0;width:1px;height:1px;margin:0}}
  .marca{{padding:16px 18px 0}}
  .menu-boton{{display:block;margin:12px 18px 14px;padding:12px 16px;border:1px solid {informe.ORO};
    border-radius:8px;color:{informe.ORO};font-weight:700;cursor:pointer;font-size:1rem;
    text-transform:none;letter-spacing:0}}
  .menu-boton::before{{content:"☰  "}}
  .menu-caja:checked + .menu-boton::before{{content:"✕  "}}
  .menu-caja:focus-visible + .menu-boton{{outline:3px solid {informe.ORO};outline-offset:2px}}
  .con-arbol > .hoja{{padding:24px 18px 72px}}
  .arbol{{display:none;padding:4px 20px 24px}}
  .menu-caja:checked ~ .arbol{{display:block}}
}}
@media print{{.lado{{display:none}}}}
.portada h1{{margin-bottom:.15em}}
.fams{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin:18px 0 0}}
.fam-card{{display:flex;flex-direction:column;border:1px solid {informe.FILETE};border-radius:10px;
  padding:20px 22px 18px;background:{informe.PANEL_ALTO};color:inherit;border-bottom:1px solid {informe.FILETE}}}
.fam-card:hover{{border-color:{informe.ORO}}}
.fam-card:hover .ln{{stroke:{informe.ORO}}}
.fam-card .q{{font-size:1.3rem}}
.fam-card .t{{font-size:1.2rem;color:{informe.TINTA};font-weight:500;margin:.25em 0 .6em;line-height:1.25}}
.fam-card .caras{{display:flex;gap:6px;margin:4px 0 12px}}
.fam-card .cara{{flex:0 0 74px;text-align:center}}
.fam-card .cara svg{{width:56px;height:auto;display:block;margin:0 auto}}
.fam-card .cara .n{{display:block;font-size:.8rem;font-weight:600;color:{informe.TINTA};margin-top:.3em}}
.fam-card .cara .r{{display:block;font-size:.75rem;color:{informe.APAGADO};line-height:1.25}}
.fam-card .d{{margin-top:auto;font-size:.93rem;color:{informe.CUERPO};border-top:1px solid {informe.FILETE_SUAVE};padding-top:10px}}
a.cifra{{display:block;color:inherit;border:1px solid {informe.FILETE}}}
a.cifra:hover{{border-color:{informe.ORO}}}
.puertas{{display:flex;flex-wrap:wrap;gap:16px;margin:30px 0 0}}
.puerta{{flex:1 1 320px;border:1px solid {informe.FILETE};border-radius:10px;
  padding:22px 24px;background:{informe.PANEL_ALTO};display:block;
  border-bottom:1px solid {informe.FILETE};color:inherit}}
.puerta:hover{{border-color:{informe.ORO}}}
.puerta .q{{display:block;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;
  color:{informe.ORO};font-weight:600}}
.puerta .t{{display:block;font-size:1.2rem;color:{informe.TINTA};font-weight:500;
  margin:.35em 0 .3em;line-height:1.25}}
.puerta .d{{font-size:.93rem;color:{informe.APAGADO};margin:0}}
form.pide{{margin:14px 0 0;max-width:720px}}
form.busca,form.fechas{{display:flex;flex-wrap:wrap;align-items:flex-end;gap:0 12px;max-width:720px;margin:0 0 18px}}
form.busca label,form.fechas label{{flex:1 1 100%}}
form.busca input{{flex:1 1 300px;width:auto}}
form.fechas input{{flex:0 1 190px;width:auto}}
form.busca button,form.fechas button{{margin-top:8px}}
ul.hallados{{list-style:none;padding:0;margin:0}}
ul.hallados li{{padding:12px 0;border-bottom:1px solid {informe.FILETE_SUAVE};line-height:1.5}}
mark{{background:{informe.FILETE_ORO};color:{informe.TINTA};padding:0 2px}}
p.insumos{{margin:4px 0 14px;font-size:.95rem;color:{informe.TINTA}}}
form.pide .par{{display:flex;flex-wrap:wrap;gap:0 18px}}
form.pide .par > div{{flex:1 1 260px}}
label{{display:block;font-size:.85rem;color:{informe.TINTA};font-weight:600;margin:18px 0 6px}}
label .ayuda{{display:block;font-weight:400;color:{informe.APAGADO};font-size:.85rem;margin-top:2px}}
input,select,textarea{{width:100%;min-height:44px;padding:10px 12px;border:1px solid {informe.APAGADO};
  border-radius:6px;background:#fff;color:{informe.TINTA};font:inherit;font-size:1rem}}
::placeholder{{color:{informe.APAGADO};opacity:1}}
input:focus,select:focus,textarea:focus{{outline:2px solid {informe.ORO};outline-offset:-1px}}
textarea{{min-height:110px;resize:vertical}}
button{{margin-top:20px;min-height:44px;padding:11px 24px;border:1px solid {informe.ORO};border-radius:6px;
  background:{informe.ORO};color:{informe.CREMA};font:inherit;font-weight:600;cursor:pointer}}
button:hover{{background:{informe.TINTA};border-color:{informe.TINTA}}}
.aviso{{font-size:.9rem;color:{informe.APAGADO};margin:.6em 0 0;max-width:720px}}
.migas{{margin:0 0 10px}}
.migas ol{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:2px 0}}
.migas li + li::before{{content:"›";margin:0 .5em;color:{informe.APAGADO}}}
.migas a{{display:inline-block;padding:3px 0}}
.resumen{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:18px 0 6px}}
tr.pasada td:first-child{{color:{informe.ERROR};font-weight:600}}
.est{{display:inline-block;padding:1px 8px;border-radius:4px;font-size:.82rem;border:1px solid {informe.FILETE};
  background:{informe.PANEL};color:{informe.CUERPO};white-space:nowrap}}
.est.mal{{color:{informe.ERROR};border-color:{informe.ERROR_FILETE};background:{informe.ERROR_FONDO}}}
.est.ok{{color:{informe.OK_};border-color:{informe.OK_};background:{informe.OK_FONDO}}}
code.cmd{{white-space:nowrap;font-size:1em}}
details.senales{{margin:6px 0 0}}
details.senales summary{{cursor:pointer;color:{informe.ORO};font-weight:600;padding:6px 0;min-height:24px}}
details.senales ul{{margin:6px 0 0;padding-left:1.2em}}
details.senales li{{margin:.35em 0}}
@media print{{.puertas,form.pide{{display:none}}}}
""" + robots.css(".cr-anima")  # los gestos de cada robot, una vez por página


def seg(x) -> str:
    """Un tramo de ruta codificado: un caso puede llamarse «tarjeta débito» (ronda 4)."""
    return urllib.parse.quote(str(x), safe='')


def e(x):
    return html.escape(str(x if x is not None else ''))


def pagina(titulo, cuerpo, hoy, nav='', activa=''):
    """La página del informe, con lo que solo el servidor necesita.

    El árbol va **dentro** de la hoja y en un `<nav>` aparte, no sustituyendo al enlace
    de vuelta: una página impresa o abierta desde el disco no tiene servidor que se lo
    sirva, y el informe tiene que seguir leyéndose igual.
    """
    # El pie de `informe.pagina` es el del informe de Vera. Una página que arma el servidor la sirve
    # Rostrum, y lo dice: lo que hay en ella lo escribió el agente que se nombra en la página.
    # Cada página dice qué es en un `<h1>`. Las que lo traen (la portada, un error) lo ponen ellas.
    if '<h1' not in cuerpo:
        cuerpo = f'<h1>{e(titulo)}</h1>' + cuerpo
    # Una hoja de estilo propia de una vista va en el `head`, no en el cuerpo (validador del W3C).
    hojas = re.findall(r'<style>.*?</style>', cuerpo, flags=re.S)
    for h_ in hojas:
        cuerpo = cuerpo.replace(h_, '', 1)
    html_ = informe.pagina(f'{titulo} · Rostrum', cuerpo, hoy, nav).replace(
        f'Producido por <strong>Vera</strong>, el agente PMO de Criterio, el {e(hoy)}.',
        f'Servido por <strong>Rostrum</strong>, el portal de Criterio, el {e(hoy)}: lo que hay aquí lo escribió '
        f'el agente que se nombra, y no se recalculó al servirlo.', 1)
    if hojas:
        html_ = html_.replace('</head>', ''.join(hojas) + '</head>', 1)
    return con_arbol(html_, activa)


# ------------------------------------------------------------- la historia
#
# Una organización real produce documentos todos los días, y ese rastro es la memoria del
# proyecto. El portal mostraba solo el presente y se sobreescribía, así que nadie podía
# saber qué se dijo antes de una decisión — ni presentar un avance, ni entender dónde está
# un proyecto. Y hay una simetría que el producto necesita: Criterio le exige a una PMO que
# lo declarado tenga evidencia; si su propio informe se sobreescribe, a la PMO no la puede
# auditar nadie.
#
# Estas tres vistas leen y no escriben, como todo lo que hace Rostrum.


def celda_paralelo(c: dict) -> str:
    """Cuántos subagentes lanzó la corrida y cuántos a la vez; en rojo si pasó de
    `execution.workers`. Es la medida que evita repetir el día en que un barrido lanzó
    cinco lectores en paralelo y agotó la cuota: lo que se excede se ve en la historia,
    no cuando el plan se acaba."""
    if c.get("subagentes") is None:
        return '<td class="n">—</td>'
    n, a_la_vez = c["subagentes"], c.get("concurrentes")
    texto = "0" if not n else f"{n} · {'¿?' if a_la_vez is None else a_la_vez} a la vez"
    if c.get("exceso"):
        return (f'<td class="n exceso" title="la configuración permite {c.get("workers")} a la vez">'
                f'{e(texto)}</td>')
    return f'<td class="n">{e(texto)}</td>'


def corridas(todas: list, h: dict, hoy: str, agente: str = '', que: str = '',
             caso: str = '') -> str:
    """Nivel 1 · la historia de las corridas de los tres agentes, de las dos fuentes.

    Cada fila dice de quién es, qué comando, sobre qué caso, cuánto tardó y qué encontró,
    y abre la página de esa corrida. Sin eso, una lista que mezcla el portafolio con
    sesenta y cinco productos no se puede leer — y separarla en tres portales sería peor.
    """
    lista = [c for c in todas
             if (not agente or c["agente"] == agente)
             and (not que or c["comando"] == que)
             and (not caso or c.get("caso") == caso)]
    activa = f'/corridas?agente={agente}&que={que}' if agente and que else '/corridas'
    migas = nav(('/corridas', 'Historia')) if not (agente or que or caso) else \
        nav(('/corridas', 'Historia'), ('', etiqueta(que) if que else (NOMBRE.get(agente, agente) if agente else caso)))
    if not lista:
        return pagina('Historia de las corridas', '<div class="bloque"><p>Todavía no hay corridas '
                      'registradas con ese filtro. Cada comando que corre deja la suya.</p></div>',
                      hoy, migas, activa)
    # Una columna que no tiene nada en ninguna fila no se muestra: tres columnas de guiones
    # hacen que la tabla no quepa y no dicen nada.
    hay = {k: any(c.get(k) not in (None, '', 0) for c in lista) for k in ('documentos', 'segundos', 'subagentes')}
    filas = []
    for c in lista:
        filas.append(
            f'<tr><td class="nw"><a href="{e(c["ruta"])}">{e((c.get("inicio") or c.get("fecha") or "").replace("T", " ")[:16])}</a></td>'
            f'<td><a href="/agente/{e(c["agente"])}">{e(NOMBRE.get(c["agente"], c["agente"]))}</a></td>'
            f'<td>{comando(c["comando"])}</td>'
            f'<td class="nw">{"<a href=" + chr(34) + "/caso/" + e(seg(c["caso"])) + chr(34) + ">" + e(c["caso"]) + "</a>" if c.get("caso") else "—"}</td>'
            + (f'<td class="n">{e(c.get("documentos") or "—")}</td>' if hay['documentos'] else '')
            + (f'<td class="n">{e(c.get("segundos") if c.get("segundos") is not None else "—")}</td>' if hay['segundos'] else '')
            + f'<td class="n">{e(c.get("hallazgos") if c.get("hallazgos") is not None else "—")}</td>'
            + (celda_paralelo(c) if hay['subagentes'] else '')
            + f'<td>{"sí" if c.get("salida") else "no"}</td></tr>')
    n_ag = len({c["agente"] for c in lista})
    cuerpo = [
        f'<p class="entrada"><b>{informe.plural(len(lista), "corrida", "corridas")}</b>'
        + (f' de <code class="cmd">{e(que)}</code>' if que else '')
        + (f' sobre <b>{e(caso)}</b>' if caso else '')
        + (f' de {e(NOMBRE.get(agente, agente))}' if agente else
           f' de {informe.plural(n_ag, "agente", "agentes")}')
        + (f', del {e(lista[0]["fecha"])}' if lista[0]["fecha"] == lista[-1]["fecha"] else
           f', de la del {e(lista[0]["fecha"])} a la del {e(lista[-1]["fecha"])}')
        + '. Ninguna se borra: el rastro de las corridas es la memoria del trabajo, y sin él no se '
        'puede sostener que algo lleva meses sin resolverse. La fecha abre la corrida.</p>',
        '<div class="bloque"><table><thead><tr><th>Inicio</th><th>Agente</th>'
        '<th>Función</th><th>Caso</th>'
        + ('<th>Docs</th>' if hay['documentos'] else '')
        + ('<th>Segundos</th>' if hay['segundos'] else '')
        + '<th>Hallazgos</th>'
        + ('<th title="subagentes que lanzó, y cuántos a la vez">Paralelo</th>' if hay['subagentes'] else '')
        + '<th title="si el comando dejó lo que mostró">Salida</th></tr></thead><tbody>',
        "".join(filas), '</tbody></table></div>']

    cuerpo.append('<p class="entrada">Lo que lleva varios cortes sin resolverse está aparte, '
                  'en <a href="/arrastres">lo que se arrastra</a>.</p>')

    if len(h["instantaneas"]) > 1:
        a, b = h["instantaneas"][-2], h["instantaneas"][-1]
        cuerpo.append(f'<p class="entrada">Para ver qué cambió campo por campo entre dos '
                      f'cortes: <a href="/corte?a={a}&b={b}">{a} → {b}</a>.</p>')
    cuerpo.append(AVISO_HISTORIA)
    return pagina('Historia de las corridas', "".join(cuerpo), hoy, migas, activa)


def linea_de_tiempo(h: dict, codigo: str, hoy: str, informe_dir: Path | None = None) -> tuple:
    """Nivel 2 · desde cuándo este caso arrastra cada señal, y cuál se resolvió.

    Devuelve (código, cuerpo). Una vista que puede fallar tiene que decir con qué estado
    responder: devolvía la página de error y el servidor la enviaba con 200, así que el
    cliente recibía un «no está» marcado como «aquí está».
    """
    senales = h["casos"].get(codigo)
    if not senales:
        return 404, error(404, f'No hay historia registrada de {codigo}', hoy)
    abiertas = {s: x for s, x in senales.items() if not x.get("resuelta_en")}
    cerradas = {s: x for s, x in senales.items() if x.get("resuelta_en")}

    def tabla(d, cabeza, extra):
        if not d:
            return ''
        out = [f'<h2>{cabeza}</h2>', '<div class="bloque"><table><thead><tr>'
               f'<th>Señal</th><th>Desde</th><th>Cortes</th><th>Seguidos</th>{extra}'
               '</tr></thead><tbody>']
        for s, x in sorted(d.items(), key=lambda i: -i[1]["seguidas"]):
            fin = f'<td>{e(x.get("resuelta_en"))}</td>' if extra else ''
            out.append(f'<tr><td>{senal(s)}</td><td class="nw">{e(x["primera"])}</td>'
                       f'<td class="n">{x["corridas"]}</td>'
                       f'<td class="n">{x["seguidas"]}</td>{fin}</tr>')
        out.append('</tbody></table></div>')
        return "".join(out)

    informe_hoy = (f' <a href="/p/{e(codigo)}">Ver su informe de hoy</a>.'
                   if informe_dir is not None and (informe_dir / f'{codigo}.html').is_file() else '')
    cuerpo = [f'<p class="entrada">Lo que las corridas han dicho de <b>{e(codigo)}</b> '
              f'entre el {e(h["desde"])} y el {e(h["hasta"])}.{informe_hoy} '
              f'<a href="/caso/{e(seg(codigo))}">Todo lo que se ha hecho sobre él</a>.</p>',
              tabla(abiertas, 'Lo que sigue abierto', ''),
              tabla(cerradas, 'Lo que se resolvió', '<th>Resuelta en</th>'),
              AVISO_HISTORIA]
    return 200, pagina(f'Desde cuándo · {codigo}', "".join(cuerpo), hoy,
                       nav(('/corridas', 'Historia'), (f'/caso/{seg(codigo)}', codigo), ('', 'Desde cuándo')), '/corridas')


def corte(estado: Path, a: str, b: str, hoy: str) -> tuple:
    """Nivel 3 · qué cambió campo por campo entre dos cortes. Devuelve (código, cuerpo)."""
    snaps = estado / 'snapshots'
    fa, fb = snaps / f'{a}.json', snaps / f'{b}.json'
    for f, cual in ((fa, a), (fb, b)):
        if not f.is_file():
            return 404, error(404, f'No hay instantánea del {cual}', hoy)
    da = json.loads(fa.read_text(encoding='utf-8'))
    db = json.loads(fb.read_text(encoding='utf-8'))
    pa = {k: v for k, v in (da.get('projects') or da).items()} if isinstance(da, dict) else {}
    pb = {k: v for k, v in (db.get('projects') or db).items()} if isinstance(db, dict) else {}

    filas = []
    for codigo in sorted(set(pa) | set(pb)):
        va, vb = pa.get(codigo) or {}, pb.get(codigo) or {}
        if not isinstance(va, dict) or not isinstance(vb, dict):
            continue
        # La ficha de hoy pone nombre a cada elemento de lista: «el proveedor «X»».
        try:
            rec = json.loads((estado / 'records' / f'{codigo}.json').read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            rec = {}
        for campo in sorted(set(va) | set(vb)):
            x, y = va.get(campo), vb.get(campo)
            if x != y:
                filas.append(f'<tr><td><a href="/caso/{e(seg(codigo))}">{e(codigo)}</a></td>'
                             f'<td>{e(informe.nombre_campo(rec, campo))}</td>'
                             f'<td>{e(x if x is not None else "—")}</td>'
                             f'<td>{e(y if y is not None else "—")}</td></tr>')
    cuerpo = [f'<p class="entrada">Lo que cambió campo por campo entre el corte del '
              f'{e(a)} y el del {e(b)}: <b>{len(filas)} cambios</b>. Es la vista que '
              f'contesta «desde cuándo» sin que nadie tenga que recordarlo.</p>']
    if filas:
        cuerpo += ['<div class="bloque"><table><thead><tr><th>Proyecto</th><th>Campo</th>'
                   f'<th>{e(a)}</th><th>{e(b)}</th></tr></thead><tbody>',
                   "".join(filas[:500]), '</tbody></table></div>']
        if len(filas) > 500:
            cuerpo.append(f'<p class="entrada">Se muestran 500 de {len(filas)}.</p>')
    else:
        cuerpo.append('<div class="bloque"><p>Ningún campo cambió entre esos dos '
                      'cortes.</p></div>')
    cuerpo.append(AVISO_HISTORIA)
    return 200, pagina(f'Qué cambió del {a} al {b}', "".join(cuerpo), hoy,
                       nav(('/corridas', 'Historia'), ('', 'Qué cambió')), '/corte')


md_a_html = rastro.md_a_html


def vista_corrida(entradas: list, agente: str, sobre: str, ident: str, hoy: str) -> tuple:
    """Una corrida, entera: las cifras que midió y lo que el comando produjo."""
    for x in entradas:
        quien, cual, d = x["area"], x.get("instancia"), x.get("_estado")
        if d is None:
            continue
        # El caso de la ruta es el del comando (`--caso PRY-200`), que no siempre es el
        # nombre de la carpeta del estado; lo que identifica la corrida es su archivo.
        if quien != agente or ((cual or '-') != sobre and not (d / 'corridas' / f'{ident}.md').is_file()):
            continue
        f = d / 'corridas' / f'{ident}.md'
        if not f.is_file():
            # Las corridas anteriores a la identidad propia se llamaban <fecha>-<que>.md.
            f = d / 'corridas' / f'{ident.rsplit("-", 1)[0]}.md' if ident[-1].isdigit() else f
        if not f.is_file():
            break
        md = f.read_text(encoding='utf-8')
        que = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', ident)
        que = re.sub(r'-\d+$', '', que)
        cmd = comando_de(agente, que)
        if cmd in (x.get('privados') or {}) or que in (x.get('privados') or {}):
            break
        cuerpo = [f'<p class="entrada">Corrida <code>{e(ident)}</code> de '
                  f'{e(NOMBRE.get(agente, agente))}{" sobre <b>" + e(sobre) + "</b>" if sobre != "-" else ""}. '
                  f'Lo que sigue es lo que la corrida escribió sola al terminar; nada de esto se '
                  f'redactó después.</p>',
                  '<div class="bloque">', DEL_AGENTE, md_a_html(md), FIN_AGENTE, '</div>', AVISO_HISTORIA]
        return 200, pagina(f'{NOMBRE.get(agente, agente)} · {etiqueta(cmd)} · {ident[:10]}', ''.join(cuerpo), hoy,
                           nav(('/corridas', 'Historia'), (f'/agente/{agente}', NOMBRE.get(agente, agente)), ('', etiqueta(cmd))),
                           f'/corridas?agente={agente}&que={cmd}')
    return 404, error(404, f'No hay corrida {ident} de {agente}', hoy)


# Va en las tres páginas, y no es un descargo de responsabilidad de relleno: un registro
# de cinco cortes diciendo que un proyecto estuvo en verde sin sustento es un artefacto
# político, y si la página no dice qué es, alguien lo va a usar para lo que no es.
AVISO_HISTORIA = (
    '<p class="entrada">Esta es la historia de <b>lo que el agente procesó de los documentos</b>, '
    'no de lo que pasó ni un juicio sobre nadie. Cada hallazgo remite al documento que lo '
    'sostiene, y un documento que se archivó tarde cambia la lectura sin que nadie haya '
    'hecho nada mal.</p>')


# El árbol de la izquierda. No es decoración: si un patrocinador tiene que preguntarle a
# alguien dónde está el histórico, el histórico no es transparente. Y lo que **no** está
# construido aparece marcado en vez de omitido, porque un menú que esconde los huecos
# promete un producto que no existe.
# ---------------------------------------------------------------- el árbol
#
# Rostrum es **uno** para los tres agentes, y el árbol es la estructura completa de la
# PMO: cada agente con sus funciones agrupadas, cada función con sus comandos, cada
# comando con cada corrida que dejó, y aparte lo mismo visto por proyecto y por producto.
# Un comando que no ha corrido aparece igual, en gris: que no haya corrido también es un
# dato, y un árbol que solo muestra lo que existe no deja ver lo que falta.
#
# Las corridas salen del disco, no de una lista que alguien mantiene: del índice que el
# arnés escribe en `.criterio/corridas/<agente>/` (una entrada por invocación de comando,
# con la página de lo que el agente mostró) y de los `corridas.json` de los estados (las
# cifras que `corrida` midió). Lo que está en disco se ve; lo que no, no.

# Los agentes salen de `agentes.json`, que escribe `scripts/familias.py` desde las familias: aquí no
# se escribe ningún nombre. La clave de cada uno es su área, la carpeta de su configuración.
REGISTRO = mapa.registro()
AGENTES = {a["area"]: a for a in REGISTRO["agentes"]}
PLUGIN = {k: a["plugin"] for k, a in AGENTES.items()}
NOMBRE = {k: a["nombre"] for k, a in AGENTES.items()}
TITULO = {k: f'{a["nombre"]} · {a["titulo"]}' for k, a in AGENTES.items()}
ROBOT_DE = {k: a["id"] for k, a in AGENTES.items()}
FAMILIA_DE = {k: a["familia"] for k, a in AGENTES.items()}
FAMILIAS = {f["sigla"]: f for f in REGISTRO["familias"]}
GRUPOS = {k: [(g["titulo"], g["linea"], [c["id"] for c in g["comandos"]]) for g in a["grupos"]]
          for k, a in AGENTES.items()}
ETIQUETA = {c["id"]: c["etiqueta"] for a in REGISTRO["agentes"] + [REGISTRO["servidor"]]
            for g in a["grupos"] for c in g["comandos"]}


def etiqueta(cmd: str) -> str:
    return ETIQUETA.get(cmd, cmd)


# El nombre de cada señal en palabras: los de la PMO son del informe de Vera, los de las otras
# familias salen de su familia.json. El código va debajo, para quien lo busca en un reporte.
SENAL = {**informe.NOMBRES, **(REGISTRO.get("senales") or {})}


def codigo(x) -> str:
    """Un nombre de código que se parte por sus guiones bajos y sus barras, no a mitad de palabra."""
    return '<code>' + re.sub(r'([_/])', r'\1<wbr>', e(x)) + '</code>'


def senal(sig: str) -> str:
    nombre = SENAL.get(sig)
    if not nombre:
        return codigo(sig)
    return f'{e(nombre[:1].upper() + nombre[1:])}<span class="cita">{codigo(sig)}</span>'


def comando(cmd: str) -> str:
    """Una función por su nombre y, debajo, el comando que la corre, entero en una línea."""
    return f'{e(etiqueta(cmd))}<span class="cita"><code class="cmd">{e(cmd)}</code></span>'


# ------------------------------------------------------------------ la marca
#
# La marca es de docs/design.md: el símbolo —el corchete y el punto, que dibuja robots.simbolo—,
# «Criterio» en Inter Tight 600 y, en cada familia, la sigla del cargo en oro con la función en
# palabras debajo. Las familias no llevan color propio: el oro es el único acento.
PROMESA = robots.PROMESA['es']
# En el celular, Rostrum se instala como una app que abre en «Tu avance». Solo se instala desde donde se sirve: la
# red de la organización o su VPN. Sin service worker, a propósito: guardaría copias de los datos en el celular.
CELULAR = ('<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/icono-180.png">'
           '<meta name="theme-color" content="#0b0b0b"><meta name="apple-mobile-web-app-capable" content="yes">'
           '<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Criterio">')


def version_rostrum() -> str:
    try:
        return json.loads((Path(__file__).resolve().parent.parent / '.claude-plugin' / 'plugin.json')
                          .read_text(encoding='utf-8')).get('version') or ''
    except (OSError, json.JSONDecodeError):
        return ''


def salud(entradas: list) -> bytes:
    """Lo que pregunta el orquestador (Azure, AWS, Google Cloud, Kubernetes, Docker): si responde, su versión y
    cuántos agentes ve. Ni nombres, ni cifras, ni la organización: esta ruta suele quedar fuera del control de acceso."""
    con_estado = sum(1 for x in entradas if x.get('_estado') is not None and x['_estado'].is_dir())
    return json.dumps({'estado': 'ok', 'rostrum': version_rostrum(), 'agentes': len(entradas),
                       'con_estado': con_estado}).encode('utf-8')


def manifiesto(l: str = 'es') -> bytes:
    return json.dumps({'name': 'Criterio · Rostrum', 'short_name': 'Criterio', 'lang': l,
                       'description': 'Tu avance con Criterio' if l == 'es' else 'Your progress with Criterio',
                       'start_url': '/avance', 'scope': '/', 'display': 'standalone',
                       'background_color': '#0b0b0b', 'theme_color': '#0b0b0b',
                       'icons': [{'src': '/icono-180.png', 'sizes': '180x180', 'type': 'image/png'},
                                 {'src': '/icono-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]},
                      ensure_ascii=False).encode('utf-8')


ICONO = 'data:image/svg+xml,' + urllib.parse.quote(robots.simbolo(informe.ORO, 64))


def nombre_familia(s_: str) -> str:
    return f'Criterio {s_.upper()}'


def logo_familia(s_: str, alto: float = 28) -> str:
    """El logotipo de una familia: el símbolo, «Criterio» en tinta y la sigla en oro."""
    return (f'<span class="logo">{robots.simbolo(informe.ORO, alto, None)}'
            f'<span class="cr">Criterio</span> <span class="sg">{e(s_.upper())}</span></span>')


# ------------------------------------------------------------ dónde trabaja
#
# El mapa guarda las rutas relativas a la carpeta raíz, para no publicar la carpeta de nadie.
# Rostrum las completa al servir, en la máquina donde corre, que es donde alguien las necesita:
# para abrir la carpeta, para saber qué está procesando cada agente y para encontrar su estado.

def ruta_completa(p) -> str:
    """Una ruta completa, entera de un clic (se selecciona sola) y partida por sus barras."""
    return '<code class="ruta">' + re.sub(r'([/\\])', r'\1<wbr>', e(str(p))) + '</code>'


def donde(x: dict, con_raiz: bool = True) -> str:
    """Dónde trabaja una instancia de un agente: la carpeta raíz, la de sus documentos con su
    marca, la de su estado y su configuración, cada una con la ruta completa en este equipo.
    Sin `con_raiz`, la raíz ya se dijo una vez para todos."""
    filas = []

    def fila(que, p, nota=''):
        if p is None:
            return
        p = Path(p)
        existe = p.exists()
        filas.append(f'<dt>{e(que)}</dt><dd>{ruta_completa(p.resolve() if existe else p)}'
                     + (f'<span class="cita">{nota}</span>' if nota else '')
                     + ('' if existe else '<span class="cita falta">Esa carpeta no existe todavía.</span>') + '</dd>')
    if con_raiz:
        fila('Carpeta raíz', x.get('_raiz'), NOTA_RAIZ)
    docs, plugin = x.get('_documentos'), PLUGIN.get(x['area'])
    dest = mapa.raiz_mod.DESTINO.get(plugin) or {}
    if docs is not None:
        m = mapa.raiz_mod.leer(docs, plugin) if dest and docs.is_dir() else None
        if m:
            nota = (f'Marcada con <code>{e(m["archivo"])}</code>' + (f' el {e(m["marcada"])}' if m.get('marcada') else '')
                    + (f' por {e(m["por"])}' if m.get('por') else '') + '.')
        elif dest:
            nota = (f'Sin marca todavía: el setup la busca y, con tu sí, deja <code>{e(dest["marca"])}</code> '
                    'para que la próxima vez la encuentre sola.')
        else:
            nota = ''
        fila('Documentos', docs, nota)
    elif x.get('_raiz') is not None:
        filas.append('<dt>Documentos</dt><dd>La configuración no dice dónde están: el agente los busca desde la '
                     'carpeta raíz.</dd>')
    fila('Estado', x.get('_estado'), 'Lo que escribe su motor. Rostrum lo sirve sin cambiarlo.')
    if x['area'] == 'portafolio':
        fila('Informe', x.get('_informe'))
    fila('Configuración', x.get('_config'))
    return (f'<div class="bloque donde"><h3>{e(NOMBRE.get(x["area"], x["area"]))}'
            + (f' · {e(x["nombre"])}' if x.get('nombre') else '') + f'</h3><dl class="rutas">{"".join(filas)}</dl></div>')


NOTA_RAIZ = 'Donde se abre la sesión del agente: la que tiene la carpeta <code>.criterio/</code>.'


def raiz_comun(suyas: list):
    raices = {Path(x['_raiz']).resolve() for x in suyas if x.get('_raiz') is not None}
    return raices.pop() if len(raices) == 1 else None


def trabaja_en(suyas: list) -> str:
    """Una línea arriba de la página: en qué carpeta trabaja la familia, y el enlace al detalle."""
    r = raiz_comun(suyas)
    if r is None:
        return ''
    return (f'<p class="trabaja"><span class="q">Trabaja en</span> {ruta_completa(r)} '
            '<a href="#donde">Dónde está cada agente</a></p>')


def seccion_donde(suyas: list, quien: str = 'cada agente') -> str:
    """«Dónde trabaja», para varias instancias: la raíz una vez, si es la misma, y debajo cada
    agente con sus carpetas. Con muchas —un Samuel por proyecto—, se pliega."""
    if not suyas:
        return ''
    r = raiz_comun(suyas)
    bloques = ''.join(donde(x, con_raiz=r is None) for x in suyas)
    if len(suyas) > 4:
        bloques = f'<details class="senales"><summary>Ver las {len(suyas)} carpetas</summary>{bloques}</details>'
    cab = (f'<dl class="rutas raiz"><dt>Carpeta raíz</dt><dd>{ruta_completa(r)}<span class="cita">{NOTA_RAIZ}</span></dd></dl>'
           if r is not None else '')
    return (f'<h2 id="donde">Dónde trabaja</h2><p class="entrada">La carpeta de {e(quien)} en este equipo, con la '
            'ruta completa. Un clic sobre una ruta la selecciona entera, para copiarla.</p>' + cab + bloques)


def caso_es(c: str) -> str:
    """Qué es un caso por la forma de su código: lo que se dice en la frase que lo presenta."""
    if re.match(r'^\d{4}-\d{2}$', c):
        return 'periodo'
    if re.match(r'^\d{4}$', c):
        return 'año'
    if c.upper().startswith('PRD'):
        return 'producto'
    if c.upper().startswith('CTR'):
        return 'contrato'
    if c.upper().startswith('PRY'):
        return 'proyecto'
    return 'caso'


# Los tres nombres históricos de `--what`; todo lo demás registra con el nombre del comando.
COMANDO_DE = {("portafolio", "sweep"): "portfolio-scan",
              ("portafolio", "report"): "portfolio-report",
              ("portafolio", "confirmation"): "portfolio-report",
              ("portafolio", "requests"): "portfolio-wake",
              ("proyecto", "sweep"): "pm-minutes", ("proyecto", "report"): "pm-report",
              ("proyecto", "confirmation"): "pm-publish",
              ("producto", "review"): "product-requirements",
              ("producto", "report"): "product-publish",
              ("producto", "crossed"): "product-trace"}


def comando_de(agente: str, que: str) -> str:
    return COMANDO_DE.get((agente, que), que)


def entradas_legado(informe_dir: Path, estado: Path) -> list:
    """Sin mapa, la familia PMO como se servía antes: el estado de Vera, el informe que produjo y
    los estados de Samuel y Alba que estén junto a él. Es lo que levanta quien solo tiene la PMO."""
    out = [{"id": "portafolio", "area": "portafolio", "instancia": None, "nombre": None,
            "_estado": estado, "_informe": informe_dir, "_config": None}]
    for quien, cual, d in portafolio.estados_de(estado)[1:]:
        out.append({"id": f"{quien}/{cual}", "area": quien, "instancia": cual, "nombre": cual,
                    "_estado": d, "_informe": None, "_config": None})
    return out


def comandos_si_comparte(area: str) -> set | None:
    """Los comandos de un agente que comparte su estado con otro de su familia —Clara y Tomás,
    Fidel y Constanza—, para que cada uno vea sus corridas y no las del vecino. `None` si el
    estado es solo suyo, como en la familia PMO."""
    a = AGENTES.get(area) or {}
    if not a.get("ambitos"):
        return None
    return {c["id"] for g in a["grupos"] for c in g["comandos"]}


def privados_de(entradas: list) -> dict:
    """Por agente, los comandos que no se publican y las señales que no se muestran: los que su familia
    marca como privados y su configuración no abre (ADR 0019). Una comisión no sale del equipo de
    quien la liquida por estar en el mapa."""
    out: dict = {}
    for x in entradas:
        for cmd, senales in (x.get("privados") or {}).items():
            d = out.setdefault(x["area"], {"comandos": set(), "senales": set()})
            d["comandos"].add(cmd)
            d["senales"] |= set(senales)
    return out


def historia(entradas: list) -> dict:
    return recordar(('historia', tuple(_clave(x) for x in entradas)), lambda: _historia(entradas))


def _historia(entradas: list) -> dict:
    """Las corridas de todos los agentes del mapa en una sola línea de tiempo, y de cada caso
    desde cuándo arrastra cada señal. Todos escriben su historia con el mismo esquema, así que se
    lee igual sin importar la familia (ADR 0010)."""
    corridas, casos, instantaneas = [], {}, []
    priv = privados_de(entradas)
    for x in entradas:
        d = x.get("_estado")
        if d is None or not d.is_dir():
            continue
        try:
            h = portafolio._historia_de(d, comandos_si_comparte(x["area"]))
        except Exception:  # un estado a medio escribir no tumba el portal
            continue
        p = priv.get(x["area"]) or {"comandos": set(), "senales": set()}
        for c in h["corridas"]:
            if c.get("que") in p["comandos"]:
                continue
            corridas.append(dict(c, agente=x["area"], sobre=c.get("caso") or x.get("instancia")))
        for codigo, senales in h["casos"].items():
            destino = casos.setdefault(codigo, {})
            for s, v in senales.items():
                if s in p["senales"]:
                    continue
                # El mismo caso visto por dos agentes: se queda la racha más larga, que es la
                # que un comité necesita; el problema no empieza de nuevo porque lo mire otro.
                if s not in destino or v["seguidas"] > destino[s]["seguidas"]:
                    destino[s] = dict(v, agente=x["area"])
        if x["area"] == "portafolio":
            instantaneas += h["instantaneas"]
    corridas.sort(key=lambda c: (c.get("fecha") or "", c.get("agente") or ""))
    return {"corridas": corridas, "casos": casos, "total": len(corridas),
            "desde": corridas[0]["fecha"] if corridas else None,
            "hasta": corridas[-1]["fecha"] if corridas else None,
            "instantaneas": sorted(set(instantaneas)),
            "agentes": sorted({c["agente"] for c in corridas})}


def indice(evidencia: Path, entradas: list) -> list:
    return recordar(('indice', str(evidencia), tuple(_clave(x) for x in entradas)), lambda: _indice(evidencia, entradas))


def _indice(evidencia: Path, entradas: list) -> list:
    """Todas las corridas que hay en disco, de las dos fuentes, en una sola lista.

    Del arnés: `.criterio/corridas/<agente>/corridas.json`, una por invocación, con la
    página de lo que el agente mostró. De los estados: las cifras que `corrida` midió;
    las que el arnés ya incrustó en una página no se repiten, las demás se listan solas,
    porque son corridas anteriores al rastro o hechas sin él.
    """
    corridas, cubiertas = [], set()
    priv = privados_de(entradas)
    for agente in PLUGIN:
        f = evidencia / agente / "corridas.json"
        if not f.is_file():
            continue
        try:
            # Ojo con el nombre: `entradas` es el mapa, y la historia de los estados se arma con él
            # más abajo. Con el mismo nombre, las corridas de la CFO y la CLO desaparecían en
            # cuanto había rastro del arnés de la PMO.
            registros = json.loads(f.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        for x in registros:
            if x.get("comando") in (priv.get(agente) or {}).get("comandos", set()):
                continue
            medidas = x.get("medidas") or []
            for m in medidas:
                if m.get("id"):
                    cubiertas.add((agente, m["id"]))
            corridas.append({
                "fuente": "arnés", "id": x["id"], "agente": agente,
                "comando": x.get("comando"), "caso": x.get("caso"), "fecha": x.get("fecha"),
                "inicio": x.get("inicio"), "fin": x.get("fin"),
                "segundos": x.get("segundos"), "salida": bool(x.get("salida")),
                "subagentes": x.get("subagentes"), "concurrentes": x.get("concurrentes"),
                "workers": x.get("workers"), "exceso": bool(x.get("exceso")),
                "hallazgos": sum((m.get("hallazgos") or 0) for m in medidas) if medidas else None,
                "documentos": next((m.get("documentos") for m in medidas if m.get("documentos")), None),
                "medidas": len(medidas),
                "ruta": f"/corrida/{agente}/{x['id']}",
                "orden": x.get("inicio") or x.get("fecha") or "",
            })
    h = historia(entradas)
    for c in h["corridas"]:
        agente = c.get("agente") or "portafolio"
        if c.get("id") and (agente, c["id"]) in cubiertas:
            continue
        ident = c.get("id") or f'{c["fecha"]}-{c["que"]}'
        corridas.append({
            "fuente": "estado", "id": ident, "agente": agente,
            "comando": comando_de(agente, c["que"]), "caso": c.get("sobre"),
            "fecha": c.get("fecha"), "inicio": c.get("fecha"), "fin": None,
            "segundos": c.get("segundos"), "salida": bool(c.get("salida")),
            "subagentes": None, "concurrentes": None, "workers": None, "exceso": False,
            "hallazgos": c.get("hallazgos"), "documentos": c.get("documentos"),
            "medidas": 1,
            # «tarjeta débito» es un caso válido; en la ruta va codificado (ronda 4, cooperativas).
            "ruta": f'/corrida/{agente}/{seg(c.get("sobre") or "-")}/{ident}',
            "orden": c.get("fecha") or "",
        })
    corridas.sort(key=lambda c: (c["orden"], c["agente"], c["id"]))
    return corridas


def familias_de(entradas: list) -> list:
    """Las familias que tienen al menos un agente en el mapa, en su orden."""
    presentes = {FAMILIA_DE[x["area"]] for x in entradas if x["area"] in FAMILIA_DE}
    return [s for s in FAMILIAS if s in presentes]


def areas_de(entradas: list) -> list:
    """Los agentes de las familias del mapa, en su orden. Una familia se ve entera aunque falte uno
    de sus agentes: su página dice qué hace y que no ha corrido, que también es un dato."""
    fams = set(familias_de(entradas))
    return [k for k in AGENTES if FAMILIA_DE[k] in fams]


# Las páginas de la PMO: el menú las agrupa bajo su familia, como las de cualquier otra.
VISTAS_PMO = (('/pmo', 'Cómo va el portafolio'), ('/decisiones', 'Lo que necesita una decisión'),
              ('/proyectos', 'Proyectos'), ('/productos', 'Productos'))


def familia_de_ruta(activa: str) -> str | None:
    """De qué familia es la página que se está mirando: esa es la que el menú deja abierta."""
    ruta = activa.split('?')[0]
    if ruta.startswith('/familia/'):
        return ruta[len('/familia/'):]
    if ruta.startswith('/agente/'):
        return FAMILIA_DE.get(ruta[len('/agente/'):])
    if ruta in dict(VISTAS_PMO):
        return 'pmo'
    m = re.search(r'agente=([a-z]+)', activa)
    return FAMILIA_DE.get(m.group(1)) if m else None


def arbol(corridas: list, activa: str = "", entradas: list | None = None, hoy: str = "") -> str:
    """El menú. Arriba, lo que pide atención; después una entrada por familia, plegada, con sus
    vistas y sus agentes dentro; después el rastro y, al final, preguntar. Una familia nueva es
    una línea más, no diez: su grupo se abre cuando se está dentro de ella. Los números que lleva
    son los que piden algo (lo vencido, lo que nadie ha respondido), no los que solo cuentan."""
    def li(ruta, texto, nota="", n=None, alerta=False):
        yo = ' aria-current="page"' if ruta == activa else ''
        cuenta = (f' <span class="n{" alerta" if alerta else ""}">{n}</span>') if n else ''
        return (f'<li><a href="{e(ruta)}"{yo}>{e(texto)}{cuenta}'
                + (f'<span class="d">{e(nota)}</span>' if nota else '') + '</a></li>')
    entradas = entradas or []
    areas = areas_de(entradas)
    at = atencion(entradas, hoy or dt.date.today().isoformat())
    abierta = familia_de_ruta(activa)
    out = [f'<header class="lado"><a class="marca" href="/">{robots.simbolo(informe.ORO, 40, None)}'
           f'<span class="m1">Criterio</span><span class="m2">{e(PROMESA)}</span>'
           '<span class="m3">Rostrum · el portal de las familias</span></a>'
           '<input type="checkbox" id="menu" class="menu-caja">',
           '<label for="menu" class="menu-boton">Menú</label>',
           '<nav class="arbol" aria-label="Menú del portal"><ul class="hoy">',
           li('/', 'Inicio', 'lo que pide atención hoy'),
           li('/avance', 'Tu avance', 'cómo avanza tu organización'),
           li('/direccion', 'La dirección', 'cada área, en una página'),
           li('/entidades', 'Entidades y países', 'qué áreas tiene cada una'),
           li('/cruces', 'Lo que cruza', 'casos de dos o más familias'),
           li('/vence', 'Lo que vence', 'con fecha, de todas las familias',
              at['pasadas'], alerta=True),
           li('/cambios', 'Qué cambió', 'señales nuevas y resueltas'),
           li('/insumos', 'Los documentos', 'de cuándo es lo que procesa cada agente', at['sin_procesar']),
           li('/buscar', 'Buscar', 'en todos los reportes'),
           '</ul><p class="g">Las familias</p>']
    for s_ in familias_de(entradas):
        f_ = FAMILIAS[s_]
        suyos = [a for a in f_["agentes"] if a in areas]
        out.append(f'<details class="fam"{" open" if s_ == abierta else ""}><summary>'
                   f'<span class="sig">{e(s_.upper())}</span><span class="fn">{e(f_["nombre"]["es"])}</span>'
                   '</summary><ul>')
        if s_ == 'pmo':
            out += [li(r, t) for r, t in VISTAS_PMO]
        else:
            out.append(li(f'/familia/{s_}', 'Lo último de la familia', 'reportes y señales abiertas'))
        out += [li(f'/agente/{a}', NOMBRE[a], AGENTES[a]["rol"]["es"]) for a in suyos]
        out.append(li(f'/familia/{s_}#donde', 'Dónde trabaja', 'la carpeta de cada agente, completa'))
        out.append('</ul></details>')
    out += ['<p class="g">El rastro</p><ul>',
            li('/corridas', 'Todas las corridas', 'qué corrió, cuándo y qué encontró'),
            li('/arrastres', 'Lo que se arrastra', 'señales que siguen corte tras corte'),
            li('/peticiones', 'Las peticiones', 'abiertas y respondidas', at['peticiones']),
            li('/consumo', 'El consumo', 'los tokens de cada familia y cada agente')]
    if "portafolio" in areas:
        out.append(li('/corte', 'Qué cambió entre dos cortes', 'campo por campo, en los proyectos'))
    out += ['</ul>',
            f'<a class="pedir" href="/#preguntar">Preguntar a un agente'
            + (f'<span class="d">{informe.plural(at["peticiones"], "petición sin responder", "peticiones sin responder")}</span>'
               if at['peticiones'] else '') + '</a>',
            '</nav></header>']
    return "".join(out)


def pendientes_con_fecha(entradas: list) -> list:
    """Lo que cada motor dejó con fecha y sin cumplir, más el próximo comité de la PMO, ordenado
    por fecha: (fecha, entrada, lo pendiente, cuándo lo calculó el motor)."""
    filas = []
    for x in entradas:
        for r in resultados_de(x):
            # La fecha de cálculo es la del motor (`hoy` de su resultado), no la del archivo.
            for v in (r['datos'].get('vence') or []):
                filas.append((v.get('fecha') or '', x, v, r['datos'].get('hoy') or r['escrito']))
        if x['area'] == 'portafolio' and x.get('_config') and x['_config'].is_file():
            try:
                ciclo = json.loads(x['_config'].read_text(encoding='utf-8')).get('cycle') or {}
            except (OSError, json.JSONDecodeError):
                ciclo = {}
            if ciclo.get('committee_next'):
                filas.append((ciclo['committee_next'], x, {'que': 'Próximo comité', 'caso': None, 'estado': 'programado',
                                                           'comando': 'steering-pack'}, None))
    filas.sort(key=lambda f: (f[0], f[1]['id'], f[2].get('que') or ''))
    return filas


def ultima_pmo(x: dict) -> dict | None:
    """El último barrido que registró Vera, con sus hallazgos: la PMO no deja `resultados.json`,
    y su cifra de hoy es la de su última corrida, con su fecha."""
    d = x.get('_estado')
    try:
        corr = json.loads((d / 'corridas.json').read_text(encoding='utf-8')) if d else []
    except (OSError, json.JSONDecodeError):
        return None
    con = [c for c in corr if isinstance(c, dict) and c.get('hallazgos') is not None]
    return con[-1] if con else None


def atencion(entradas: list, hoy: str) -> dict:
    """Lo que pide atención, contado de lo que ya escribieron los motores: nada se recalcula."""
    hoy = hoy[:10]
    try:
        en30 = (dt.date.fromisoformat(hoy) + dt.timedelta(days=30)).isoformat()
    except ValueError:
        en30 = ''
    filas = pendientes_con_fecha(entradas)
    senales, privadas = {}, set()
    for x in entradas:
        s_ = FAMILIA_DE.get(x['area'])
        res = resultados_de(x)
        n = sum(_senales(r) for r in res)
        if any(r.get('privadas') for r in res):
            privadas.add(s_)
        if x['area'] == 'portafolio':
            n += (ultima_pmo(x) or {}).get('hallazgos') or 0
        senales[s_] = senales.get(s_, 0) + n
    return {'pasadas': sum(1 for f_, *_ in filas if f_ and f_ < hoy),
            'pronto': sum(1 for f_, *_ in filas if f_ and hoy <= f_ <= en30),
            'total': len(filas), 'senales': senales, 'privadas': privadas,
            'peticiones': sum(len(pendientes(x['_estado'], ROBOT_DE.get(x['area']))) for x in entradas
                              if x.get('_estado') is not None and x['_estado'].is_dir()),
            'sin_procesar': sum(1 for x in entradas if (insumos(x) or {}).get('nuevos'))}


def con_arbol(pagina_html: str, activa: str = "") -> str:
    """Deja en la página el sitio del árbol; el servidor lo rellena al servir, porque el
    árbol depende de lo que haya en disco en ese momento."""
    if 'class="arbol"' in pagina_html or '<div class="hoja">' not in pagina_html:
        return pagina_html
    return (pagina_html
            .replace('</style>', EXTRA + '</style>', 1)
            .replace('<div class="hoja">',
                     f'<div class="con-arbol"><!--ARBOL {activa} --><div class="hoja">', 1)
            .replace('</div></body></html>', '</div></div></body></html>', 1))


def rellenar_arbol(pagina_html: str, corridas: list, entradas: list | None = None, hoy: str = '') -> str:
    m = re.search(r'<!--ARBOL (.*?) -->', pagina_html)
    if not m:
        return pagina_html
    return pagina_html.replace(m.group(0), arbol(corridas, m.group(1).strip(), entradas, hoy), 1)


def arrastres(h: dict, hoy: str, entradas: list | None = None) -> str:
    """Lo que lleva varios cortes sin resolverse: la lista con la que se arma un comité."""
    filas = []
    for codigo, senales in h["casos"].items():
        for sig, x in senales.items():
            if x["seguidas"] >= 2 and not x.get("resuelta_en"):
                filas.append((x["seguidas"], codigo, sig, x["primera"]))
    filas.sort(reverse=True)
    cuerpo = ['<p class="entrada">Una señal que sonó una vez es ruido. Una que lleva varios '
              'cortes seguidos es una decisión que nadie ha tomado. Esta es la lista, de la más '
              'vieja a la más nueva.</p>']
    if not filas:
        cuerpo.append('<div class="bloque"><p>Nada lleva dos cortes seguidos todavía: hace falta '
                      'más de una corrida para que algo se arrastre.</p></div>')
    else:
        dec = decisiones_por_caso(entradas or [])
        cuerpo += ['<div class="bloque"><table><thead><tr><th>Caso</th><th>Señal</th>'
                   '<th>Cortes seguidos</th><th>Desde</th><th>Decisión registrada</th></tr></thead><tbody>']
        for n_, codigo, sig, desde in filas[:200]:
            d_ = dec.get(codigo) or []
            cuerpo.append(f'<tr><td><a href="/caso/{e(seg(codigo))}">{e(codigo)}</a></td>'
                          f'<td>{senal(sig)}</td><td class="n">{n_}</td>'
                          f'<td class="nw">{e(desde)}</td><td>{frase_decision(d_[-1]) if d_ else "—"}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    cuerpo.append(AVISO_HISTORIA)
    return pagina('Lo que se arrastra', "".join(cuerpo), hoy, nav(('/corridas', 'Historia'), ('', 'Lo que se arrastra')), '/arrastres')


def vista_agente(todas: list, agente: str, hoy: str, entradas: list | None = None) -> tuple:
    """Qué hace un agente, función por función, y cada corrida que dejó.

    Es el catálogo que antes estorbaba en el menú: aquí es lo que alguien busca cuando
    quiere saber qué hizo el agente, con el nombre de cada comando explicado.
    """
    if agente not in GRUPOS:
        return 404, error(404, f'No hay agente {agente}', hoy)
    por = {}
    for c in todas:
        if c["agente"] == agente:
            por.setdefault(c["comando"], []).append(c)
    total = sum(len(v) for v in por.values())
    cuerpo = [f'<div class="agente-cab">{robots.svg(ROBOT_DE[agente], informe.TINTA, informe.ORO, animado=True, estilo=False)}'
              # Cada parte en su propio nodo: así cada una se sirve en inglés por su lado.
              f'<p class="entrada"><b>{e(NOMBRE[agente])}</b>, <span>{e(TITULO[agente].split(" · ")[1])}</span>, '
              f'de <span>{e(nombre_familia(FAMILIA_DE[agente]))}</span>, <span>{e(FAMILIAS[FAMILIA_DE[agente]]["nombre"]["es"].lower())}</span>: '
              f'{len(sum((c for _, _, c in GRUPOS[agente]), []))} funciones en '
              f'{len(GRUPOS[agente])} grupos, <b>{informe.plural(total, "corrida registrada", "corridas registradas")}</b>. Un comando sin '
              f'corridas no ha corrido; que no haya corrido también es un dato.</p></div>',
              trabaja_en([x for x in (entradas or []) if x['area'] == agente])]
    for grupo, que_es, cmds in GRUPOS[agente]:
        cuerpo.append(f'<h2>{e(grupo)}</h2><p class="entrada">{e(que_es)}</p>'
                      '<div class="bloque"><table><thead><tr><th>Función</th><th>Comando</th>'
                      '<th>Corridas</th><th>Última</th></tr></thead><tbody>')
        for cmd in cmds:
            suyas = por.get(cmd, [])
            ultima = suyas[-1] if suyas else None
            cuerpo.append(
                f'<tr><td>{e(etiqueta(cmd))}</td><td><code class="cmd">/{e(PLUGIN[agente])}:{e(cmd)}</code></td>'
                f'<td class="n"><a href="/corridas?agente={e(agente)}&amp;que={e(cmd)}">{len(suyas)}</a></td>'
                f'<td>{"<a href=" + chr(34) + e(ultima["ruta"]) + chr(34) + ">" + e((ultima.get("inicio") or ultima.get("fecha") or "").replace("T", " ")[:16]) + "</a>" if ultima else "—"}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    # Los reportes que dejó su motor, de cada instancia del mapa. Los de la PMO son su informe.
    for x in [x for x in (entradas or []) if x['area'] == agente and agente != 'portafolio']:
        reps = reportes_de(x)
        if not reps:
            continue
        cuerpo.append('<h2>Sus reportes' + (f' · {e(x["nombre"])}' if x.get('nombre') else '') + '</h2>'
                      '<div class="bloque"><table><thead><tr><th>Reporte</th><th>Archivo</th><th>Escrito</th>'
                      '</tr></thead><tbody>')
        for rp in reps:
            cuerpo.append(f'<tr><td><a href="{e(ruta_reporte(x, rp["ruta"]))}">{e(ETIQUETA.get(rp["comando"], rp["comando"]))}</a></td>'
                          f'<td>{codigo(rp["ruta"])}</td><td class="nw">{e(rp["escrito"])}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    cuerpo.append(seccion_donde([x for x in (entradas or []) if x['area'] == agente], NOMBRE[agente]))
    cuerpo.append(AVISO_HISTORIA)
    fam = FAMILIA_DE[agente]
    return 200, pagina(f'{NOMBRE[agente]} · {TITULO[agente].split(" · ")[1]}', "".join(cuerpo), hoy,
                       nav(*([(f'/familia/{fam}', nombre_familia(fam))] if any(FAMILIA_DE.get(x['area']) == fam for x in entradas or []) else []),
                           ('', NOMBRE[agente])), f'/agente/{agente}')


def vista_caso(todas: list, h: dict, informe_dir: Path, codigo: str, hoy: str, entradas: list | None = None) -> tuple:
    """Todo lo que los agentes han hecho sobre un caso: un proyecto, un producto, un contrato, un
    periodo. Lo que vence sobre él también cuenta: «lo que vence» enlaza a cada caso que nombra."""
    suyas = [c for c in todas if c.get("caso") == codigo]
    senales = h["casos"].get(codigo) or {}
    vence = [f for f in pendientes_con_fecha(entradas or []) if f[2].get('caso') == codigo]
    if not suyas and not senales and not vence and not (informe_dir / f'{codigo}.html').is_file() \
            and not decisiones_por_caso(entradas or []).get(codigo):
        return 404, error(404, f'No hay nada sobre {codigo}', hoy)
    que_es = caso_es(codigo)
    enlaces = []
    if (informe_dir / f'{codigo}.html').is_file():
        enlaces.append(f'<a href="/p/{e(codigo)}">su informe de hoy</a>')
    if senales:
        enlaces.append(f'<a href="/historia/{e(seg(codigo))}">desde cuándo arrastra cada señal</a>')
    cuerpo = [f'<p class="entrada"><b>{e(codigo)}</b>: {informe.plural(len(suyas), "corrida", "corridas")} '
              f'de los agentes sobre este {que_es}'
              + (' · ' + ' · '.join(enlaces) if enlaces else '') + '.</p>']
    if suyas:
        cuerpo += ['<div class="bloque"><table><thead><tr><th>Inicio</th><th>Agente</th>'
                   '<th>Función</th><th>Hallazgos</th><th>Salida</th></tr></thead><tbody>']
        for c in suyas:
            cuerpo.append(
                f'<tr><td class="nw"><a href="{e(c["ruta"])}">{e((c.get("inicio") or c.get("fecha") or "").replace("T", " ")[:16])}</a></td>'
                f'<td><a href="/agente/{e(c["agente"])}">{e(NOMBRE.get(c["agente"], c["agente"]))}</a></td>'
                f'<td>{comando(c["comando"])}</td>'
                f'<td class="n">{e(c.get("hallazgos") if c.get("hallazgos") is not None else "—")}</td>'
                f'<td>{"sí" if c.get("salida") else "no"}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    else:
        cuerpo.append('<div class="bloque"><p>Ningún comando ha corrido sobre este caso en '
                      'particular; lo que sigue viene de las corridas que lo procesaron junto con '
                      'otros, y cada señal dice de qué agente es.</p></div>')
    if senales:
        abiertas = sorted((x["seguidas"], sig, x["primera"], x.get("agente")) for sig, x in senales.items()
                          if not x.get("resuelta_en"))
        if abiertas:
            cuerpo += ['<h2>Lo que sigue abierto</h2>',
                       '<div class="bloque"><table><thead><tr><th>Señal</th><th>Agente</th><th>Desde</th>'
                       '<th>Cortes seguidos</th></tr></thead><tbody>']
            for n_, sig, desde, quien_ in sorted(abiertas, reverse=True, key=lambda z: (z[0], z[1])):
                cuerpo.append(f'<tr><td>{senal(sig)}</td>'
                              f'<td>{"<a href=" + chr(34) + "/agente/" + e(quien_) + chr(34) + ">" + e(NOMBRE.get(quien_, quien_)) + "</a>" if quien_ else "—"}</td>'
                              f'<td class="nw">{e(desde)}</td><td class="n">{n_}</td></tr>')
            cuerpo.append('</tbody></table></div>')
    decs = decisiones_por_caso(entradas or []).get(codigo) or []
    if decs:
        cuerpo += ['<h2>Las decisiones registradas en el portal</h2>',
                   '<div class="bloque"><p>Las dejó una persona en Rostrum. No apagan ninguna señal: el agente las acusa y '
                   'pide el documento que las formaliza, y la señal se resuelve cuando ese documento llega a su motor.</p><ul>']
        cuerpo += [f'<li>{frase_decision(r)}</li>' for r in decs]
        cuerpo.append('</ul></div>')
    if vence:
        cuerpo += ['<h2>Lo que vence</h2>', '<div class="bloque"><table><thead><tr><th>Fecha</th><th>Agente</th>'
                   '<th>Qué</th><th>Estado</th></tr></thead><tbody>']
        for fecha_, x, v, _ in vence:
            cuerpo.append(f'<tr><td class="nw">{e(fecha_)}</td><td><a href="/agente/{e(x["area"])}">{e(NOMBRE.get(x["area"], x["area"]))}</a></td>'
                          f'<td>{e(v.get("que"))}</td><td>{e(v.get("estado") or "—")}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    cuerpo.append(AVISO_HISTORIA)
    return 200, pagina(f'{codigo} · todo lo que se ha hecho sobre este {que_es}', "".join(cuerpo), hoy,
                       nav(('/corridas', 'Historia'), ('', codigo)), '/corridas')


def vista_rastro(evidencia: Path, agente: str, ident: str, hoy: str, privados: set = frozenset()) -> tuple:
    """La página de una corrida que dejó el arnés, servida con el árbol encima. La de un comando
    privado no se sirve (ADR 0019)."""
    f = evidencia / agente / f"{ident}.html"
    que = re.sub(r"-\d+$", "", ident[11:])
    if agente not in PLUGIN or not SEGURO.match(ident) or not f.is_file() or que in privados:
        return 404, error(404, f'No hay corrida {ident} de {agente}', hoy)
    return 200, con_arbol(accesible(f.read_text(encoding="utf-8")), f'/corridas?agente={agente}&que={que}')


def accesible(h: str) -> str:
    """Una corrida guardada con una versión anterior del arnés se sirve con la estructura de hoy:
    salto al contenido, `main` y un `h1` con su título. El archivo no se toca: es evidencia."""
    if '<main' in h:
        # Ya trae la estructura; las tablas, con su caja y su teclado como las de hoy.
        if 'class="tabla"' in h:
            return h
        return informe.tablas(h).replace('</body>', informe.DESLIZA + '</body>', 1)
    titulo = re.search(r'<title>(.*?)</title>', h, re.S)
    h1 = f'<h1>{titulo.group(1)}</h1>' if titulo and '<h1' not in h else ''
    h = h.replace('<body><div class="hoja">',
                  '<body><a class="saltar" href="#contenido">Saltar al contenido</a><div class="hoja">'
                  f'<main id="contenido" tabindex="-1">{h1}', 1)
    if '<main' not in h:
        return h
    h = re.sub(r'<div class="pie">(.*?)</div>', r'</main><footer class="pie">\1</footer>', h, count=1, flags=re.S)
    h = h.replace('<title>', '<link rel="icon" href="data:,"><title>', 1)
    return informe.tablas(h).replace('</body>', informe.DESLIZA + '</body>', 1)


def nav(*pasos) -> str:
    """Las migas: desde la portada hasta donde está el lector, que va sin enlace. `pasos` son
    pares (ruta, texto); el último es la página actual y su ruta se ignora."""
    items = [('/', 'Inicio')] + list(pasos)
    out = []
    for i, (ruta, texto) in enumerate(items):
        ultimo = i == len(items) - 1 and i > 0
        out.append(f'<li aria-current="page">{e(texto)}</li>' if ultimo
                   else f'<li><a href="{e(ruta)}">{e(texto)}</a></li>')
    return '<nav class="migas" aria-label="Estás en"><ol>' + ''.join(out) + '</ol></nav>'



# ---------------------------------------------------------------- la cola

def buzon(estado: Path) -> Path:
    return estado / 'peticiones'


def guardar_peticion(estado: Path, datos: dict) -> dict:
    """Escribe una petición y nada más. El agente la lee cuando despierta."""
    carpeta = buzon(estado)
    carpeta.mkdir(parents=True, exist_ok=True)
    ahora = dt.datetime.now(dt.timezone.utc)
    registro = {
        'id': ahora.strftime('%Y%m%d-%H%M%S-') + uuid.uuid4().hex[:6],
        'recibida': ahora.isoformat(timespec='seconds'),
        'asunto': datos.get('asunto') or 'otra',
        'proyecto': (datos.get('proyecto') or '').strip()[:40] or None,
        'para': (datos.get('para') or '').strip()[:80] or None,
        'agente': (datos.get('agente') or '').strip()[:40] or None,
        'de': (datos.get('de') or '').strip()[:80] or None,
        'texto': (datos.get('texto') or '').strip()[:4000],
        'respondida': None,
    }
    (carpeta / f"{registro['id']}.json").write_text(
        json.dumps(registro, ensure_ascii=False, indent=2), encoding='utf-8')
    return registro


def pendientes(estado: Path, agente: str | None = None) -> list:
    """Las peticiones sin responder de un estado; con `agente`, solo las suyas, porque dos agentes
    de una familia pueden compartir el estado."""
    salida = []
    for f in sorted(buzon(estado).glob('*.json')):
        try:
            r = json.loads(f.read_text(encoding='utf-8'))
        except (json.JSONDecodeError, OSError):
            continue
        if not r.get('respondida') and (agente is None or r.get('agente') in (None, agente)):
            salida.append(r)
    return salida


# ---------------------------------------------------------------- frescura

def frescura(informe_dir: Path, estado: Path, entradas: list | None = None) -> dict:
    """De cuándo es lo que se está mirando. Sin esto, nadie sabe si el informe
    es de hoy o de hace tres semanas, y un informe viejo sin fecha miente."""
    portada = informe_dir / 'index.html'
    generado = None
    if portada.exists():
        generado = dt.datetime.fromtimestamp(
            portada.stat().st_mtime, dt.timezone.utc).isoformat(timespec='seconds')
    cad = estado / 'cadencia.json'
    proximo = None
    if cad.exists():
        try:
            proximo = json.loads(cad.read_text(encoding='utf-8')).get('next_wake')
        except (json.JSONDecodeError, OSError):
            pass
    # Qué hay publicado sale de los archivos, no de una lista aparte: si `informe.py`
    # dejó de escribir una página, aquí se nota en vez de seguir prometiéndola.
    paginas = sorted(p.stem for p in informe_dir.glob('*.html')
                     if p.stem not in ('index', 'decisiones', 'proyectos', 'productos')
                     and not p.stem.startswith('producto-'))
    productos = sorted(p.stem[len('producto-'):] for p in informe_dir.glob('producto-*.html'))
    entradas = entradas if entradas is not None else [{"id": "portafolio", "area": "portafolio", "_estado": estado}]
    agentes = []
    for x in entradas:
        ultimo = resultados_de(x)
        agentes.append({'id': x['id'], 'agente': NOMBRE.get(x['area'], x['area']),
                        'ultimo': max((r['escrito'] for r in ultimo), default=None),
                        'peticiones': len(pendientes(x['_estado'], ROBOT_DE.get(x['area']))) if x.get('_estado') else 0})
    return {'informe_generado': generado, 'proxima_corrida': proximo,
            'proyectos': paginas, 'productos': productos,
            'peticiones_abiertas': sum(a['peticiones'] for a in agentes),
            'agentes': agentes}


# ------------------------------------------------------- lo que escriben los motores
#
# Las familias CFO y CLO no producen un informe HTML: su motor escribe `resultados.json` y un
# `reporte-<comando>.md` por comando, donde le toca. Rostrum los encuentra en el estado de cada
# entrada del mapa y los muestra tal cual. No los recalcula: la fecha de cada uno es la del motor.

def resultados_de(x: dict) -> list:
    return recordar(('resultados',) + _clave(x), lambda: _resultados_de(x))


def _resultados_de(x: dict) -> list:
    """El `resultados.json` más reciente de cada ámbito del estado —el cierre, el presupuesto, los
    contratos, el cumplimiento—, con lo que el motor escribió y cuándo."""
    d = x.get('_estado')
    if d is None or not d.is_dir():
        return []
    por_ambito = {}
    suyos = set((AGENTES.get(x['area']) or {}).get('ambitos') or [])
    ocultas = {s for v in (x.get('privados') or {}).values() for s in v}
    for f in d.rglob('resultados.json'):
        rel = f.relative_to(d)
        if rel.parts[0] in ('corridas', 'peticiones', 'cache') or (suyos and rel.parts[0] not in suyos):
            continue
        ambito = rel.parts[0]
        if ambito not in por_ambito or f.stat().st_mtime > por_ambito[ambito].stat().st_mtime:
            por_ambito[ambito] = f
    out = []
    for ambito, f in sorted(por_ambito.items()):
        try:
            datos = json.loads(f.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            continue
        # Lo privado no sale (ADR 0019, ADR 0023), pero la página no puede decir «sin señales» de un
        # reporte cuyas señales se dejaron fuera: se sabe que hubo, no cuántas ni cuáles.
        privadas = False
        if ocultas and isinstance(datos, dict):
            privadas = any(a.get('signal') in ocultas for a in datos.get('alertas') or [])
            datos = dict(datos, alertas=[a for a in datos.get('alertas') or [] if a.get('signal') not in ocultas],
                         partes={k: v for k, v in (datos.get('partes') or {}).items() if k not in (x.get('privados') or {})})
        out.append({'ambito': ambito, 'ruta': f.relative_to(d).as_posix(), 'datos': datos, 'privadas': privadas,
                    'escrito': dt.datetime.fromtimestamp(f.stat().st_mtime, dt.timezone.utc).isoformat(timespec='seconds')})
    return out


def reportes_de(x: dict) -> list:
    return recordar(('reportes',) + _clave(x), lambda: _reportes_de(x))


def _reportes_de(x: dict) -> list:
    """Los reportes que el motor dejó en el estado, del más nuevo al más viejo."""
    d = x.get('_estado')
    if d is None or not d.is_dir():
        return []
    suyos = set((AGENTES.get(x['area']) or {}).get('ambitos') or [])
    fs = [f for f in d.rglob('reporte-*.md') if f.relative_to(d).parts[0] not in ('corridas', 'peticiones', 'cache')
          and (not suyos or f.relative_to(d).parts[0] in suyos) and f.stem[len('reporte-'):] not in (x.get('privados') or {})]
    return [{'ruta': f.relative_to(d).as_posix(), 'comando': f.stem[len('reporte-'):],
             'escrito': dt.datetime.fromtimestamp(f.stat().st_mtime, dt.timezone.utc).isoformat(timespec='seconds')[:16].replace('T', ' ')}
            for f in sorted(fs, key=lambda f: (-f.stat().st_mtime, str(f)))]


def privadas_de_agente(a: str) -> str:
    """La frase que reemplaza a las señales que el portal deja fuera: por qué no están y dónde se leen."""
    claves = sorted({v.get('config') for v in ((AGENTES.get(a) or {}).get('privados') or {}).values() if v.get('config')})
    porque = 'la configuración no lo abre' + (' (' + ', '.join(f'<code>{e(c)}</code>' for c in claves) + ')' if claves else '')
    return f'Tiene señales que no se publican en este portal: {porque}. Se leen en el reporte, en la carpeta del agente.'


def ruta_reporte(x: dict, rel: str) -> str:
    return f"/reporte/{seg(x['area'])}/{seg(x.get('instancia') or '-')}/" + "/".join(seg(s) for s in rel.split("/"))


def quien(x: dict) -> str:
    """El agente y su instancia, como se nombran en una tabla: «Clara · Entidad de ejemplo»."""
    n = NOMBRE.get(x['area'], x['area'])
    return f"{n} · {x['nombre']}" if x.get('nombre') else n


def edad(iso, ahora=None):
    if not iso:
        return None
    ahora = ahora or dt.datetime.now(dt.timezone.utc)
    try:
        return (ahora - dt.datetime.fromisoformat(iso)).days
    except ValueError:
        return None


# ---------------------------------------------------------------- la memoria corta
#
# Cada página recorre el estado de todos los agentes del mapa: la portada, el árbol y lo que pide
# atención lo leen otra vez en cada visita. Con doce familias son decenas de recorridos por página.
# Lo leído se guarda unos segundos (ROSTRUM_CACHE_SEGUNDOS, 20 por omisión; 0 la apaga) y una
# petición nueva lo borra. Nada se calcula aquí: se recuerda lo que ya estaba en disco.

CACHE_SEGUNDOS = float(os.environ.get('ROSTRUM_CACHE_SEGUNDOS', '20') or 0)
_MEMORIA: dict = {}
_CANDADO = threading.Lock()


def recordar(clave, fn):
    if CACHE_SEGUNDOS <= 0:
        return fn()
    ahora = time.monotonic()
    with _CANDADO:
        v = _MEMORIA.get(clave)
    if v is not None and ahora - v[0] < CACHE_SEGUNDOS:
        return v[1]
    r = fn()
    with _CANDADO:
        _MEMORIA[clave] = (ahora, r)
    return r


def olvidar():
    with _CANDADO:
        _MEMORIA.clear()


def _clave(x: dict) -> tuple:
    return (x.get('id'), str(x.get('_estado')), str(x.get('_documentos')))


# ---------------------------------------------------------------- los documentos de cada agente
#
# La portada dice de cuándo es lo que se ve; esto dice de cuándo es lo que el agente procesó. Una
# señal calculada sobre una exportación de hace dos meses se ve igual que una de ayer, y no lo es.
# Se cuentan los archivos de cada carpeta de primer nivel y la fecha del más reciente, sin nombres:
# el nombre de un archivo puede decir más de lo que el portal debe publicar.

OCULTOS = re.compile(r'^(\.|~\$|estado-)|\.(lock|tmp)$', re.I)
TOPE_ARCHIVOS = 20000
# La marca que deja el setup en la carpeta de documentos es del agente, no un documento.
MARCAS = {d.get('marca') for d in mapa.raiz_mod.DESTINO.values() if d.get('marca')}


def insumos(x: dict) -> dict | None:
    """Las carpetas de documentos de una entrada del mapa: cuántos archivos, de cuándo es el más
    reciente y cuántos llegaron después de la última corrida del agente."""
    d = x.get('_documentos')
    if d is None or not Path(d).is_dir():
        return None

    def leer():
        ultima = max((r['escrito'] for r in resultados_de(x)), default=None)
        if ultima is None:
            h = (ultima_pmo(x) or {}) if x['area'] == 'portafolio' else {}
            ultima = h.get('fecha')
        corte = dt.datetime.fromisoformat(ultima).timestamp() if ultima and 'T' in ultima else (
            dt.datetime.fromisoformat(ultima + 'T23:59:59+00:00').timestamp() if ultima else None)
        carpetas, vistos, nuevos = {}, 0, 0
        for raiz_, dirs, archivos in os.walk(d):
            dirs[:] = sorted(z for z in dirs if not OCULTOS.search(z))
            rel = Path(raiz_).relative_to(d).parts
            nombre = rel[0] if rel else '(la carpeta misma)'
            for a in archivos:
                if OCULTOS.search(a) or a in MARCAS:
                    continue
                vistos += 1
                if vistos > TOPE_ARCHIVOS:
                    break
                try:
                    m = os.stat(os.path.join(raiz_, a)).st_mtime
                except OSError:
                    continue
                c = carpetas.setdefault(nombre, {'carpeta': nombre, 'archivos': 0, 'reciente': 0.0, 'nuevos': 0})
                c['archivos'] += 1
                c['reciente'] = max(c['reciente'], m)
                if corte is not None and m > corte:
                    c['nuevos'] += 1
                    nuevos += 1
        filas = []
        for c in sorted(carpetas.values(), key=lambda c: c['carpeta']):
            filas.append(dict(c, reciente=dt.datetime.fromtimestamp(c['reciente'], dt.timezone.utc).isoformat(timespec='seconds')))
        return {'carpetas': filas, 'archivos': sum(c['archivos'] for c in filas),
                'reciente': max((c['reciente'] for c in filas), default=None),
                'nuevos': nuevos if corte is not None else None, 'ultima_corrida': ultima,
                'tope': vistos > TOPE_ARCHIVOS}
    return recordar(('insumos',) + _clave(x), leer)


def linea_insumos(x: dict, hoy: str) -> str:
    """Una frase para la página de la familia: de cuándo es lo que procesó este agente."""
    i = insumos(x)
    if not i or not i['archivos']:
        return ''
    dias = edad(i['reciente'])
    out = (f'<p class="insumos">Sus documentos: <b>{informe.plural(i["archivos"], "archivo", "archivos")}</b>, '
           f'el más reciente del {e(i["reciente"][:10])}' + (f' (hace {informe.plural(dias, "día", "días")})' if dias and dias > 0 else '') + '. ')
    if i['nuevos']:
        out += (f'<b>{informe.plural(i["nuevos"], "archivo llegó", "archivos llegaron")} después de su última corrida</b>: '
                'lo de arriba todavía no lo incluye. ')
    return out + f'<a href="/insumos#{e(seg(x["id"]))}">Por carpeta</a>.</p>'


def vista_insumos(entradas: list, hoy: str) -> tuple:
    filas, sin = [], []
    for x in sorted(entradas, key=lambda x: (list(AGENTES).index(x['area']) if x['area'] in AGENTES else 99, x['id'])):
        i = insumos(x)
        if i is None:
            sin.append(x)
            continue
        filas.append((x, i))
    pendientes_ = sum(1 for _, i in filas if i['nuevos'])
    cuerpo = [f'<p class="entrada">De cuándo es lo que procesa cada agente: cuántos archivos hay en cada carpeta de sus '
              'documentos, la fecha del más reciente y cuántos llegaron después de su última corrida. La fecha es la '
              'de modificación del archivo en este equipo, no la que dice el documento. Los nombres de los archivos no '
              'se publican.</p>']
    if pendientes_:
        cuerpo.append(f'<p class="aviso">{informe.plural(pendientes_, "agente tiene", "agentes tienen")} documentos que '
                      'llegaron después de su última corrida: lo que muestran sus páginas todavía no los incluye.</p>')
    for x, i in filas:
        cab = (f'<h2 id="{e(seg(x["id"]))}" class="t"><a href="/agente/{e(x["area"])}">{e(quien(x))}</a> · '
               f'{e(nombre_familia(FAMILIA_DE.get(x["area"], "")))}</h2>')
        ult = (f'Su última corrida: <b>{e((i["ultima_corrida"] or "")[:16].replace("T", " "))}</b>.'
               if i['ultima_corrida'] else 'Todavía no ha corrido.')
        cuerpo.append(f'<div class="bloque">{cab}<p>{ult}'
                      + (f' <b>{informe.plural(i["nuevos"], "archivo nuevo", "archivos nuevos")}</b> desde entonces.' if i['nuevos'] else '')
                      + '</p>')
        if not i['carpetas']:
            cuerpo.append('<p>La carpeta de documentos está vacía.</p></div>')
            continue
        cuerpo.append('<table class="apila"><thead><tr><th>Carpeta</th><th class="num">Archivos</th><th>El más reciente</th>'
                      '<th class="num">Después de la última corrida</th></tr></thead><tbody>')
        for c in i['carpetas']:
            dias = edad(c['reciente'])
            cuerpo.append(f'<tr><td><code>{e(c["carpeta"])}</code></td><td class="num">{c["archivos"]}</td>'
                          f'<td class="nw">{e(c["reciente"][:10])}' + (f' · hace {informe.plural(dias, "día", "días")}' if dias and dias > 0 else '') + '</td>'
                          f'<td class="num">{c["nuevos"] if i["ultima_corrida"] else "—"}</td></tr>')
        cuerpo.append('</tbody></table>' + ('<p class="entrada">Se contaron los primeros 20 000 archivos.</p>' if i['tope'] else '') + '</div>')
    if sin:
        cuerpo.append('<div class="bloque"><h2 class="t">Sin carpeta de documentos en el mapa</h2><p>'
                      + ', '.join(e(quien(x)) for x in sin)
                      + '. Su configuración no dice dónde están, o la carpeta no existe en este equipo.</p></div>')
    return 200, pagina('De cuándo son los documentos', "".join(cuerpo), hoy, nav(('', 'Los documentos')), '/insumos')


# ---------------------------------------------------------------- las peticiones, todas

def peticiones_todas(entradas: list) -> list:
    """Todas las peticiones del mapa, abiertas y respondidas. Dos agentes de una familia comparten
    el estado: cada buzón se lee una vez."""
    vistos, out = set(), []
    for x in entradas:
        d = x.get('_estado')
        if d is None or not buzon(d).is_dir():
            continue
        b = buzon(d).resolve()
        if b in vistos:
            continue
        vistos.add(b)
        for f in sorted(b.glob('*.json')):
            try:
                r = json.loads(f.read_text(encoding='utf-8'))
            except (OSError, json.JSONDecodeError):
                continue
            if isinstance(r, dict):
                out.append(dict(r, _area=x['area']))
    return out


def vista_peticiones(entradas: list, hoy: str) -> tuple:
    todas_ = peticiones_todas(entradas)
    abiertas = sorted((r for r in todas_ if not r.get('respondida')), key=lambda r: r.get('recibida') or '')
    hechas = sorted((r for r in todas_ if r.get('respondida')), key=lambda r: (r.get('respondida') or '', r.get('recibida') or ''), reverse=True)

    def fila(r, con_respuesta):
        texto = r.get('texto') or ''
        corto = texto if len(texto) <= 280 else texto[:280].rsplit(' ', 1)[0] + '…'
        out = (f'<tr><td class="nw">{e((r.get("recibida") or "")[:16].replace("T", " "))}</td>'
               f'<td>{e(r.get("para") or NOMBRE.get(r.get("_area"), r.get("_area") or "—"))}</td>'
               f'<td>{e(ASUNTO_CORTO.get(r.get("asunto"), r.get("asunto") or "—"))}</td>'
               f'<td>{("<a href=" + chr(34) + "/caso/" + e(seg(r["proyecto"])) + chr(34) + ">" + e(r["proyecto"]) + "</a>") if r.get("proyecto") else "—"}</td>'
               f'<td>{e(r.get("de") or "no lo dijo")}</td><td>{e(corto)}</td>')
        if con_respuesta:
            out += (f'<td class="nw">{e(r.get("respondida"))}</td>'
                    f'<td>{e(r.get("respuesta")) if r.get("respuesta") else "<span class=" + chr(34) + "cita" + chr(34) + ">El agente la respondió en su corrida; no dejó el texto aquí.</span>"}</td>')
        return out + '</tr>'

    cab = '<th>Recibida</th><th>Para</th><th>Asunto</th><th>Caso</th><th>Quién</th><th>Lo que pidió</th>'
    cuerpo = ['<p class="entrada">Lo que la gente le ha pedido a los agentes desde este portal. Una abierta la toma su agente '
              'en la próxima corrida; una respondida dice cuándo y, si el agente la dejó, la respuesta. Nada de esto '
              'cambia una ficha.</p>',
              f'<h2>Abiertas · {len(abiertas)}</h2>']
    if abiertas:
        cuerpo += [f'<div class="bloque"><table class="apila"><thead><tr>{cab}</tr></thead><tbody>',
                   ''.join(fila(r, False) for r in abiertas), '</tbody></table></div>']
    else:
        cuerpo.append('<div class="bloque"><p>Ninguna petición espera respuesta.</p></div>')
    cuerpo.append(f'<h2>Respondidas · {len(hechas)}</h2>')
    if hechas:
        cuerpo += [f'<div class="bloque"><table class="apila"><thead><tr>{cab}<th>Respondida</th><th>Respuesta</th></tr></thead><tbody>',
                   ''.join(fila(r, True) for r in hechas[:200]), '</tbody></table></div>']
        if len(hechas) > 200:
            cuerpo.append(f'<p class="entrada">Se muestran las 200 más recientes de {len(hechas)}.</p>')
    else:
        cuerpo.append('<div class="bloque"><p>Todavía no hay peticiones respondidas.</p></div>')
    cuerpo.append('<p class="entrada"><a href="/#preguntar">Dejar una petición</a>.</p>')
    return 200, pagina('Las peticiones', "".join(cuerpo), hoy, nav(('', 'Las peticiones')), '/peticiones')


def decisiones_por_caso(entradas: list) -> dict:
    """Las decisiones que alguien dejó en el portal, por caso. No apagan ninguna señal: se muestran
    junto a ella, con quién y cuándo, hasta que el documento que la formaliza llegue al motor."""
    out = {}
    for r in peticiones_todas(entradas):
        if r.get('asunto') == 'decidir' and r.get('proyecto'):
            out.setdefault(r['proyecto'], []).append(r)
    for v in out.values():
        v.sort(key=lambda r: r.get('recibida') or '')
    return out


def frase_decision(r: dict) -> str:
    texto = r.get('texto') or ''
    corto = texto if len(texto) <= 160 else texto[:160].rsplit(' ', 1)[0] + '…'
    # Quién y lo que escribió son de la persona: en inglés van como los dejó.
    return (f'<span>{e(r.get("de") or "Alguien")}</span> el {e((r.get("recibida") or "")[:10])}: {DEL_AGENTE}«{e(corto)}»{FIN_AGENTE}'
            + (' · acusada por el agente' if r.get('respondida') else ' · el agente aún no la acusa'))


# ---------------------------------------------------------------- qué cambió, en todas las familias

def vista_cambios(entradas: list, hoy: str, desde: str = '', hasta: str = '') -> tuple:
    """Las señales que aparecieron y las que se resolvieron entre dos fechas, en todas las familias,
    desde la historia de corridas que cada agente deja con el mismo esquema (ADR 0010)."""
    try:
        hasta = dt.date.fromisoformat(hasta).isoformat() if hasta else hoy[:10]
        desde = dt.date.fromisoformat(desde).isoformat() if desde else (dt.date.fromisoformat(hasta) - dt.timedelta(days=30)).isoformat()
    except ValueError:
        return 400, error(400, 'Las fechas van como AAAA-MM-DD', hoy)
    h = historia(entradas)
    nuevas, resueltas, siguen = [], [], 0
    for codigo, senales in h['casos'].items():
        for sig, x in senales.items():
            if desde <= (x.get('primera') or '') <= hasta:
                nuevas.append((x.get('primera'), codigo, sig, x))
            if x.get('resuelta_en') and desde <= x['resuelta_en'] <= hasta:
                resueltas.append((x['resuelta_en'], codigo, sig, x))
            elif not x.get('resuelta_en') and (x.get('primera') or '') < desde:
                siguen += 1

    def tabla(filas, col):
        out = [f'<div class="bloque"><table class="apila"><thead><tr><th>{col}</th><th>Familia</th><th>Agente</th>'
               '<th>Caso</th><th>Señal</th></tr></thead><tbody>']
        for fecha_, codigo, sig, x in sorted(filas, key=lambda z: (z[0] or '', z[1]), reverse=True)[:300]:
            a = x.get('agente') or ''
            out.append(f'<tr><td class="nw">{e(fecha_)}</td><td>{e(nombre_familia(FAMILIA_DE.get(a, "")) if a in FAMILIA_DE else "—")}</td>'
                       f'<td>{("<a href=" + chr(34) + "/agente/" + e(a) + chr(34) + ">" + e(NOMBRE.get(a, a)) + "</a>") if a else "—"}</td>'
                       f'<td><a href="/caso/{e(seg(codigo))}">{e(codigo)}</a></td><td>{senal(sig)}</td></tr>')
        out.append('</tbody></table></div>')
        return ''.join(out)

    cuerpo = [f'<p class="entrada">Lo que cambió del <b>{e(desde)}</b> al <b>{e(hasta)}</b> en las señales de todas las '
              'familias, desde las corridas que cada agente registró. Una señal es nueva el día de la primera corrida '
              'que la encontró, y resuelta el de la primera que ya no la encontró.</p>',
              f'<form class="fechas" method="get" action="/cambios"><label for="desde">Desde</label>'
              f'<input id="desde" name="desde" type="date" value="{e(desde)}"><label for="hasta">Hasta</label>'
              f'<input id="hasta" name="hasta" type="date" value="{e(hasta)}"><button type="submit">Ver</button></form>',
              '<div class="resumen">'
              f'<a class="cifra{" mala" if nuevas else ""}" href="#nuevas"><span class="n">{len(nuevas)}</span><span class="q">señales nuevas</span></a>'
              f'<a class="cifra" href="#resueltas"><span class="n">{len(resueltas)}</span><span class="q">resueltas</span></a>'
              f'<a class="cifra" href="/arrastres"><span class="n">{siguen}</span><span class="q">abiertas desde antes</span></a></div>',
              '<h2 id="nuevas">Las nuevas</h2>',
              tabla(nuevas, 'Apareció') if nuevas else '<div class="bloque"><p>Ninguna señal apareció en esas fechas.</p></div>',
              '<h2 id="resueltas">Las resueltas</h2>',
              tabla(resueltas, 'Se resolvió') if resueltas else '<div class="bloque"><p>Ninguna señal se resolvió en esas fechas.</p></div>']
    if 'portafolio' in areas_de(entradas):
        cuerpo.append('<p class="entrada">En los proyectos, el cambio campo por campo entre dos cortes está en '
                      '<a href="/corte">Qué cambió entre dos cortes</a>.</p>')
    cuerpo.append(AVISO_HISTORIA)
    return 200, pagina('Qué cambió', "".join(cuerpo), hoy, nav(('/corridas', 'Historia'), ('', 'Qué cambió')), '/cambios')


# ---------------------------------------------------------------- buscar

ETIQUETAS_HTML = re.compile(r'<(script|style)\b.*?</\1>|<[^>]+>', re.S | re.I)


def textos_buscables(entradas: list) -> list:
    """Lo que el portal ya publica, como texto: cada reporte de cada agente y cada página del informe
    de la PMO. Lo privado no entra, porque `reportes_de` ya lo deja fuera."""
    def leer():
        out = []
        for x in entradas:
            d = x.get('_estado')
            for rp in reportes_de(x):
                try:
                    t = (d / rp['ruta']).read_text(encoding='utf-8')
                except (OSError, UnicodeDecodeError):
                    continue
                out.append({'titulo': f'{ETIQUETA.get(rp["comando"], rp["comando"])} · {quien(x)}',
                            'ruta': ruta_reporte(x, rp['ruta']), 'fecha': rp['escrito'], 'texto': t})
            inf = x.get('_informe')
            if x['area'] == 'portafolio' and inf is not None and Path(inf).is_dir():
                for p in sorted(Path(inf).glob('*.html')):
                    try:
                        t = html.unescape(ETIQUETAS_HTML.sub(' ', p.read_text(encoding='utf-8')))
                    except (OSError, UnicodeDecodeError):
                        continue
                    out.append({'titulo': f'Informe de la PMO · {p.stem}', 'ruta': '/' + p.name,
                                'fecha': dt.datetime.fromtimestamp(p.stat().st_mtime, dt.timezone.utc).isoformat()[:16].replace('T', ' '),
                                'texto': re.sub(r'\s+', ' ', t)})
        return out
    return recordar(('buscables', tuple(_clave(x) for x in entradas)), leer)


def vista_buscar(entradas: list, hoy: str, q: str = '') -> tuple:
    q = (q or '').strip()[:80]
    cuerpo = [f'<form class="busca" method="get" action="/buscar" role="search"><label for="q">Buscar en los reportes</label>'
              f'<input id="q" name="q" type="search" value="{e(q)}" minlength="3" maxlength="80" '
              'placeholder="Un caso, un contrato, un proveedor, un activo"><button type="submit">Buscar</button></form>']
    if len(q) < 3:
        cuerpo.append('<p class="entrada">Busca en todo lo que el portal publica: los reportes de cada agente y el informe de '
                      'la PMO. Escribe al menos tres letras; da igual si van con mayúscula.</p>')
        return 200, pagina('Buscar', "".join(cuerpo), hoy, nav(('', 'Buscar')), '/buscar')
    patron = re.compile(re.escape(q), re.I)
    hallados = []
    for t in textos_buscables(entradas):
        ms = list(patron.finditer(t['texto']))
        if not ms:
            continue
        m = ms[0]
        a, b = max(0, m.start() - 90), min(len(t['texto']), m.end() + 90)
        trozo = t['texto'][a:b].replace('\n', ' ')
        # El recorte es de quien escribió el reporte: en inglés va como está.
        frag = (DEL_AGENTE + ('…' if a else '') + e(trozo[:m.start() - a]) + f'<mark>{e(trozo[m.start() - a:m.end() - a])}</mark>'
                + e(trozo[m.end() - a:]) + ('…' if b < len(t['texto']) else '') + FIN_AGENTE)
        hallados.append((len(ms), t, frag))
    hallados.sort(key=lambda z: (-z[0], z[1]['titulo']))
    cuerpo.append(f'<p class="entrada"><b>{informe.plural(len(hallados), "documento", "documentos")}</b> con «{e(q)}».</p>')
    if hallados:
        cuerpo.append('<div class="bloque"><ul class="hallados">')
        for n_, t, frag in hallados[:100]:
            cuerpo.append(f'<li><a href="{e(t["ruta"])}">{e(t["titulo"])}</a> <span class="cita">'
                          f'{e(t["fecha"])} · {informe.plural(n_, "vez", "veces")}</span><br>{frag}</li>')
        cuerpo.append('</ul></div>')
    return 200, pagina(f'Buscar «{q}»', "".join(cuerpo), hoy, nav(('', 'Buscar')), '/buscar')


# ---------------------------------------------------------------- las páginas

def tarjeta_familia(s_: str, entradas: list, at: dict, fr: dict) -> str:
    """Una familia en la portada: su sigla y su función, sus agentes con su robot, una línea de lo
    que tiene hoy y una sola puerta, la de la familia."""
    f_ = FAMILIAS[s_]
    areas = areas_de(entradas)
    suyos = [a for a in f_["agentes"] if a in areas]
    caras = ''.join(f'<span class="cara">{robots.svg(ROBOT_DE[a], informe.TINTA, informe.ORO, animado=True, estilo=False)}'
                    f'<span class="n">{e(NOMBRE[a])}</span><span class="r">{e(AGENTES[a]["rol"]["es"])}</span></span>'
                    for a in suyos)
    if s_ == 'pmo':
        n_p, n_d = len(fr.get('proyectos') or []), len(fr.get('productos') or [])
        hoy_tiene = f'{informe.plural(n_p, "proyecto", "proyectos")} y {informe.plural(n_d, "producto", "productos")} con su informe'
        ult = next((ultima_pmo(x) for x in entradas if x['area'] == 'portafolio'), None)
        if ult:
            hoy_tiene += f' · {informe.plural(ult["hallazgos"], "señal", "señales")} en el barrido del {ult.get("fecha")}'
    else:
        n_s = at['senales'].get(s_, 0)
        hoy_tiene = (informe.plural(n_s, 'señal abierta', 'señales abiertas') if n_s else
                     'Sus señales no se publican aquí' if s_ in at.get('privadas', ()) else 'Sin señales abiertas')
        if n_s and s_ in at.get('privadas', ()):
            hoy_tiene += ' y otras que no se publican aquí'
    return (f'<a class="fam-card" href="/familia/{e(s_)}"><span class="q">{logo_familia(s_, 30)}</span>'
            f'<span class="t">{e(f_["nombre"]["es"])}</span><span class="caras">{caras}</span>'
            f'<span class="d">{e(hoy_tiene)}</span></a>')


def portada(fr: dict, hoy: str, org: str = '', entradas: list | None = None) -> str:
    entradas = entradas if entradas is not None else [{"id": "portafolio", "area": "portafolio"}]
    areas = areas_de(entradas)
    con_pmo = "portafolio" in areas
    otras = [s for s in familias_de(entradas) if s != "pmo"]
    dias = edad(fr.get('informe_generado'))
    if not con_pmo:
        sello = ('Cada familia dice en su página de cuándo es lo que se ve. Nada se recalcula al '
                 'abrir el portal: lo que se sirve es lo que el motor de cada agente ya escribió.')
    elif fr.get('informe_generado') is None:
        sello = ('<strong>Todavía no hay informe de la PMO.</strong> Alguien tiene que correr '
                 '<code>/portfolio-report html</code> antes de que el portafolio muestre algo.')
    elif dias and dias > 7:
        sello = (f"El informe de la PMO que se sirve aquí se produjo hace "
                 f"<strong>{informe.plural(dias, 'día', 'días')}</strong>. "
                 f"No se recalcula al abrir esta página: lo que ves es de esa fecha.")
    else:
        sello = (f"El informe de la PMO que se sirve aquí se produjo "
                 f"{'hoy' if not dias else 'hace ' + informe.plural(dias, 'día', 'días')}. "
                 f"No se recalcula al abrir esta página.")
    raiz_mapa = next((x['_raiz'] for x in entradas if x.get('_raiz') is not None), None)
    if raiz_mapa is not None:
        sello += f' Sirve el mapa de {ruta_completa(Path(raiz_mapa).resolve())}.'
    prox = fr.get('proxima_corrida')
    if prox and con_pmo:
        sello += f" La próxima corrida de Vera es el <strong>{e(prox)}</strong>."

    abiertas = fr.get('peticiones_abiertas') or 0
    cola = ''
    if abiertas:
        cola = (f'<p class="aviso">Hay {informe.plural(abiertas, "petición sin responder", "peticiones sin responder")}. '
                f'Cada agente toma las suyas en su próxima corrida. <a href="/peticiones">Verlas, con las respondidas</a>.</p>')

    opciones = ''.join(f'<option value="{k}">{e(v)}</option>' for k, v in ASUNTOS.items())
    destinos = ''.join(f'<option value="{e(x["id"])}">{e(quien(x))}</option>'
                       for x in sorted(entradas, key=lambda x: (list(AGENTES).index(x["area"]) if x["area"] in AGENTES else 99, x["id"]))
                       if x.get("_estado") is not None)
    at = atencion(entradas, hoy)
    n_senales = sum(at['senales'].values())
    cifras = [
        (at['pasadas'], 'con la fecha ya pasada', '/vence', bool(at['pasadas'])),
        (at['pronto'], 'vencen en los próximos 30 días', '/vence', False),
    ]
    if n_senales or otras:
        cifras.append((n_senales, 'señales abiertas en las familias', '#familias', False))
    cifras.append((at['peticiones'], 'preguntas sin responder', '/peticiones', False))
    if at['sin_procesar']:
        cifras.append((at['sin_procesar'], 'agentes con documentos que llegaron después de su última corrida', '/insumos', False))
    resumen = ''.join(f'<a class="cifra{" mala" if mala else ""}" href="{r}"><span class="n">{n}</span>'
                      f'<span class="q">{e(q)}</span></a>' for n, q, r, mala in cifras)
    tarjetas = ''.join(tarjeta_familia(s_, entradas, at, fr) for s_ in familias_de(entradas))

    cuerpo = f"""<div class="portada">
<span class="ante">{e(org) if org else 'Criterio'}</span>
<h1>Lo que pide atención hoy</h1>
<p class="pie-cab">{sello}</p>
<div class="resumen">{resumen}</div>
<p class="entrada"><a href="/avance">Tu avance</a>: las señales que se abren y se resuelven mes a mes, lo que vence, el uso de los agentes y su consumo.</p>

<h2 id="familias">Las familias</h2>
<div class="fams">{tarjetas}</div>

<h2 id="preguntar">Pedirle algo a un agente</h2>
<p>Esto no le contesta ahora: <strong>deja la pregunta escrita</strong> y el agente la
toma en su próxima corrida. Sirve para lo que el portal no alcanza a responder —
por qué un dato dice lo que dice, o que algo no coincide con lo que tú sabes.</p>
{cola}
<form class="pide" method="post" action="/peticion">
  <label for="para">Para quién</label>
  <select id="para" name="para">{destinos}</select>
  <label for="asunto">De qué se trata</label>
  <select id="asunto" name="asunto">{opciones}</select>
  <div class="par">
    <div><label for="proyecto">Caso <span class="ayuda">Si aplica: PRY-001, CTR-101, 2026-09</span></label>
      <input id="proyecto" name="proyecto" maxlength="40"></div>
    <div><label for="de">Quién pregunta <span class="ayuda">Tu nombre, para que te respondan</span></label>
      <input id="de" name="de" maxlength="80" autocomplete="name"></div>
  </div>
  <label for="texto">Qué necesitas <span class="ayuda">Obligatorio. Escríbelo como se lo dirías a la persona responsable.</span></label>
  <textarea id="texto" name="texto" maxlength="4000" required></textarea>
  <button type="submit">Dejar la petición</button>
</form>
<p class="aviso"><strong>Esta página no pide contraseña</strong>, así que quien pregunta
es quien dice ser y nada más. No escribas aquí nada que no pondrías en un correo
interno.</p>
</div>"""
    return pagina(f'Inicio · {org}' if org else 'Inicio', cuerpo, hoy, '', '/')


# --------------------------------------------------------- las familias CFO y CLO

def _senales(r: dict) -> int:
    return len((r.get('datos') or {}).get('alertas') or [])


def cabeza_familia(s_: str) -> str:
    """El título de la página de una familia: su logotipo y, debajo, la función en palabras."""
    return f'<h1 class="fam-h1">{logo_familia(s_, 44)}</h1><p class="fn-h1">{e(FAMILIAS[s_]["nombre"]["es"])}</p>'


def vista_familia(entradas: list, sigla: str, hoy: str) -> tuple:
    """Una familia: cada agente del mapa con lo último que escribió su motor y sus reportes."""
    if sigla not in FAMILIAS:
        return 404, error(404, f'No hay familia {sigla}', hoy)
    f = FAMILIAS[sigla]
    suyas = [x for x in entradas if FAMILIA_DE.get(x['area']) == sigla]
    if not suyas:
        return 404, error(404, f'{nombre_familia(sigla)}, {f["nombre"]["es"].lower()}, no está en el mapa de este portal', hoy)
    if sigla == 'pmo':
        return 200, familia_pmo(f, entradas, hoy)
    cuerpo = [cabeza_familia(sigla),
              f'<p class="entrada"><a href="/resumen/{e(sigla)}">El resumen ejecutivo, en una página que se imprime</a>.</p>',
              f'<p class="entrada">{e(f["estado"]["es"])}. Lo que sigue es lo '
              'último que escribió el motor de cada agente, con la fecha en que lo escribió: aquí no se '
              'recalcula nada. Cada reporte se abre tal como lo dejó el agente.</p>',
              trabaja_en(suyas)]
    for a in f["agentes"]:
        for x in [x for x in suyas if x['area'] == a]:
            res = resultados_de(x)
            reps = reportes_de(x)
            cuerpo.append(f'<div class="agente-cab">{robots.svg(ROBOT_DE[a], informe.TINTA, informe.ORO, animado=True, estilo=False)}'
                          f'<h2 class="t"><a href="/agente/{e(a)}">{e(NOMBRE[a])}</a>, '
                          f'{e(AGENTES[a]["titulo"])}' + (f' · {e(x["nombre"])}' if x.get('nombre') else '')
                          + (f' · {informe.plural(len(pendientes(x["_estado"], ROBOT_DE[a])), "petición abierta", "peticiones abiertas")}' if x.get('_estado') and pendientes(x['_estado'], ROBOT_DE[a]) else '')
                          + '</h2></div>')
            li_ = linea_insumos(x, hoy)
            if li_:
                cuerpo.append(li_)
            if not res and not reps:
                cuerpo.append('<div class="bloque"><p>El agente todavía no ha dejado nada en su estado: '
                              'su primer comando es el setup.</p></div>')
                continue
            for r in res:
                d = r['datos']
                corte_ = d.get("periodo") or d.get("anio") or d.get("corte") or "—"
                alertas = d.get('alertas') or []
                # El nombre del ámbito sale del título del agente («la tesorería»), con su tilde; la
                # carpeta no la lleva.
                # Con un solo ámbito, o con el resultado en la raíz del estado (Ofelia), el título es el
                # del agente, sin su artículo: el nombre del archivo no le dice nada a quien lee.
                raiz_ = '/' not in r['ruta']
                tit = re.sub(r'^(el|la|los|las) ', '', AGENTES[a].get('titulo') or '') if (len(AGENTES[a].get('ambitos') or []) == 1 or raiz_) else ''
                cuerpo.append(f'<div class="bloque"><h3>{e((tit or str(r["ambito"])).capitalize())} · {e(corte_)}</h3>'
                              f'<p>Calculado por el motor el <b>{e(d.get("hoy") or "—")}</b>, escrito el '
                              f'{e(r["escrito"][:16].replace("T", " "))}. '
                              + (f'<b>{informe.plural(len(alertas), "señal abierta", "señales abiertas")}</b>.'
                                 if alertas else '' if r.get('privadas') else 'Sin señales abiertas.')
                              + (f' {privadas_de_agente(a)}' if r.get('privadas') else '') + '</p>')
                if alertas:
                    cuerpo.append(f'<details class="senales"><summary>Ver {"la señal" if len(alertas) == 1 else "las " + str(len(alertas)) + " señales"}</summary><ul>')
                    for al in alertas[:60]:
                        cuerpo.append(f'<li>{senal(al.get("signal") or "")}'
                                      + (f'<br>{e(al.get("detail"))}' if al.get("detail") else '') + '</li>')
                    cuerpo.append('</ul></details>')
                cuerpo.append('</div>')
            if reps:
                cuerpo.append('<div class="bloque"><h3>Sus reportes</h3><table><thead><tr><th>Reporte</th><th>Comando</th><th>Escrito</th>'
                              '</tr></thead><tbody>')
                for rp in reps[:12]:
                    cuerpo.append(f'<tr><td><a href="{e(ruta_reporte(x, rp["ruta"]))}">{e(ETIQUETA.get(rp["comando"], rp["comando"]))}</a></td>'
                                  f'<td><code class="cmd">{e(rp["comando"])}</code></td><td class="nw">{e(rp["escrito"])}</td></tr>')
                cuerpo.append('</tbody></table></div>')
                if len(reps) > 12:
                    cuerpo.append(f'<p class="entrada">Se muestran los 12 más recientes de {len(reps)}; el resto está en la '
                                  f'<a href="/agente/{e(a)}">página del agente</a>.</p>')
    cuerpo.append(seccion_donde(suyas))
    return 200, pagina(f'{nombre_familia(sigla)} · {f["nombre"]["es"]}', "".join(cuerpo), hoy,
                       nav(('', nombre_familia(sigla))), f'/familia/{sigla}')


def familia_pmo(f: dict, entradas: list, hoy: str) -> str:
    """La familia PMO tiene su propio informe, el de Vera: su página de familia lleva a sus cuatro
    vistas y presenta a sus tres agentes, como la de cualquier otra familia."""
    areas = areas_de(entradas)
    vistas = (('/pmo', 'Cómo va el portafolio', 'Lo que solo se ve mirando todo junto: los verdes que la '
               'evidencia no sostiene, lo que lleva semanas en silencio, quién patrocina más de una cosa.'),
              ('/decisiones', 'Lo que necesita una decisión', 'El material del comité: cada decisión como pregunta '
               'cerrada, con la consecuencia de no tomarla.'),
              ('/proyectos', 'Proyectos', 'El informe de cada uno: qué declara, qué dice la evidencia y el '
               'documento del que salió cada dato.'),
              ('/productos', 'Productos', 'El producto completo, incluso cuando lo construyen proyectos que '
               'reportan a comités distintos.'))
    cuerpo = [cabeza_familia('pmo'),
              f'<p class="entrada">{e(f["estado"]["es"])}. El informe de la PMO lo produce Vera; '
              'aquí se sirve tal como lo dejó, sin recalcular nada.</p>',
              trabaja_en([x for x in entradas if FAMILIA_DE.get(x['area']) == 'pmo']),
              '<p class="entrada"><a href="/resumen/pmo">El resumen ejecutivo, en una página que se imprime</a>.</p>',
              '<div class="puertas">']
    cuerpo += [f'<a class="puerta" href="{r}"><span class="t">{e(t)}</span><p class="d">{e(d_)}</p></a>'
               for r, t, d_ in vistas]
    cuerpo.append('</div><h2>Sus agentes</h2>')
    for a in [a for a in f["agentes"] if a in areas]:
        cuerpo.append(f'<div class="agente-cab">{robots.svg(ROBOT_DE[a], informe.TINTA, informe.ORO, animado=True, estilo=False)}'
                      f'<h3 class="t"><a href="/agente/{e(a)}">{e(NOMBRE[a])}</a>, {e(AGENTES[a]["titulo"])}'
                      f'<span class="cita">{e(AGENTES[a]["rol"]["es"])}</span></h3></div>')
    cuerpo.append(seccion_donde([x for x in entradas if FAMILIA_DE.get(x['area']) == 'pmo']))
    return pagina(f'{nombre_familia("pmo")} · {f["nombre"]["es"]}', "".join(cuerpo), hoy,
                  nav(('', nombre_familia('pmo'))), '/familia/pmo')


RESUMEN_CSS = f"""<style>
.ej-cifras{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:14px 0 10px}}
.ej-ag{{width:100%;border-collapse:collapse;margin:8px 0 4px}}
.ej-ag td{{vertical-align:top;padding:7px 8px;border-top:1px solid {informe.FILETE_SUAVE}}}
.ej-ag td.n{{white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}}
.ej-pie{{font-size:.82rem;color:{informe.APAGADO};margin-top:12px}}
@page{{size:A4;margin:10mm}}
@media print{{
  .con-arbol > .lado,.lado,.arbol,.idioma,.menu-boton,.menu-caja,.migas,footer.pie,.ej-imprimir{{display:none!important}}
  .hoja{{padding:0!important}}
  body{{font-size:9pt;line-height:1.35}}
  h1,.fam-h1{{margin:0!important}}
  .fn-h1,.entrada{{margin:.2em 0!important}}
  h2{{font-size:1.05rem;margin:.6em 0 .2em!important}}
  .cifra{{padding:6px 10px!important}}
  .cifra .n{{font-size:1.4rem!important}}
  .ej-ag td{{padding:4px 6px}}
}}
</style>"""


def vista_resumen(entradas: list, sigla: str, hoy: str) -> tuple:
    """El resumen ejecutivo de una familia, en una página que se imprime: lo que cada motor dejó,
    contado y ordenado. No recalcula nada: las cifras son las de la familia y las de lo que vence."""
    if sigla not in FAMILIAS:
        return 404, error(404, f'No hay familia {sigla}', hoy)
    f = FAMILIAS[sigla]
    suyas = [x for x in entradas if FAMILIA_DE.get(x['area']) == sigla]
    if not suyas:
        return 404, error(404, f'{nombre_familia(sigla)}, {f["nombre"]["es"].lower()}, no está en el mapa de este portal', hoy)
    hoy_d = hoy[:10]
    try:
        en30 = (dt.date.fromisoformat(hoy_d) + dt.timedelta(days=30)).isoformat()
    except ValueError:
        en30 = ''
    filas = pendientes_con_fecha(suyas)
    pasadas = [r for r in filas if r[0] and r[0] < hoy_d]
    pronto = [r for r in filas if r[0] and hoy_d <= r[0] <= en30]
    lineas, total, privadas = [], 0, False
    entidades = sorted({x.get('nombre') for x in suyas if x.get('nombre')})
    for a in f["agentes"]:
        for x in [x for x in suyas if x['area'] == a]:
            res = resultados_de(x)
            ocultas = any(r.get('privadas') for r in res)
            privadas = privadas or ocultas
            cuenta = {}
            for r in res:
                for al in (r['datos'].get('alertas') or []):
                    s_ = al.get('signal') or ''
                    cuenta[s_] = cuenta.get(s_, 0) + 1
            n = sum(cuenta.values())
            fecha = max((r['datos'].get('hoy') or r['escrito'][:10] for r in res), default='')
            if a == 'portafolio':
                ult = ultima_pmo(x) or {}
                n += ult.get('hallazgos') or 0
                fecha = fecha or (ult.get('fecha') or '')
            total += n
            top = sorted(cuenta.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
            que = '; '.join(f'{e((SENAL.get(s_) or s_))} ({k})' for s_, k in top) if top else (
                'Ver su informe' if a == 'portafolio' and n else
                'Sus señales no se publican en este portal' if ocultas else
                'Sin señales abiertas' if fecha else 'Todavía no ha corrido')
            if top and ocultas:
                que += '; y otras que no se publican en este portal'
            nombre_ = quien(x) if len(entidades) > 1 else NOMBRE.get(a, a)
            lineas.append(f'<tr><td><b>{e(nombre_)}</b><br><span class="cita">{e(AGENTES[a]["titulo"])}</span></td>'
                          f'<td class="n">{n}</td><td>{que}</td><td class="n">{e(fecha or "—")}</td></tr>')
    cuerpo = [RESUMEN_CSS, cabeza_familia(sigla),
              f'<p class="entrada"><b>Resumen ejecutivo al {e(hoy_d)}</b>'
              + (f' · {e(entidades[0])}' if len(entidades) == 1 else '') + '. Lo que dejó el motor de cada agente, '
              'contado: aquí no se recalcula nada, y cada fila dice cuándo calculó su agente.</p>',
              '<div class="ej-cifras">'
              f'<div class="cifra"><span class="n">{total}</span><span class="q">señales abiertas</span></div>'
              f'<div class="cifra{" mala" if pasadas else ""}"><span class="n">{len(pasadas)}</span><span class="q">con la fecha ya pasada</span></div>'
              f'<div class="cifra"><span class="n">{len(pronto)}</span><span class="q">vencen en 30 días</span></div></div>',
              '<table class="ej-ag"><thead><tr><th>Agente</th><th>Señales</th><th>Las que más se repiten</th>'
              '<th>Calculado</th></tr></thead><tbody>', *lineas, '</tbody></table>']
    primero = (pasadas + pronto)[:5]
    if primero:
        cuerpo.append('<h2>Lo primero que vence</h2><table class="ej-ag"><tbody>')
        for fecha_, x, v, _ in primero:
            pas = fecha_ < hoy_d
            cuerpo.append(f'<tr><td class="n">{e(fecha_)}{"<br><span class=" + chr(34) + "cita" + chr(34) + ">ya pasó</span>" if pas else ""}</td>'
                          f'<td>{e(v.get("que"))}' + (f' · {e(v["caso"])}' if v.get('caso') and str(v['caso']) not in str(v.get('que')) else '') + '</td>'
                          f'<td>{e(NOMBRE.get(x["area"], x["area"]))}</td></tr>')
        cuerpo.append('</tbody></table>')
    cuerpo.append('<p class="ej-pie">Análisis contrastado contra la evidencia, para la decisión de quien la firma: cada '
                  'cifra sale de los documentos que procesó su agente, y su detalle está en la página de la familia y en lo que vence.'
                  + (' Hay señales que la configuración no publica en este portal.' if privadas else '') + '</p>'
                  f'<p class="ej-imprimir aviso">Para llevarlo a una reunión: imprime esta página o guárdala como PDF; '
                  f'cabe en una hoja. El detalle: <a href="/familia/{e(sigla)}">la familia</a> · <a href="/vence">lo que vence</a>.</p>')
    return 200, pagina(f'{nombre_familia(sigla)} · resumen ejecutivo', "".join(cuerpo), hoy,
                       nav((f'/familia/{sigla}', nombre_familia(sigla)), ('', 'Resumen ejecutivo')), f'/familia/{sigla}')


def vista_reporte(entradas: list, area: str, instancia: str, rel: str, hoy: str) -> tuple:
    """Un reporte, tal como lo escribió el motor: el servidor solo lo convierte a página."""
    x = next((x for x in entradas if x['area'] == area and (x.get('instancia') or '-') == instancia), None)
    partes = rel.split('/')
    if x is None or x.get('_estado') is None or not partes or not all(SEGURO.match(s) for s in partes) \
            or not partes[-1].startswith('reporte-') or not partes[-1].endswith('.md'):
        return 404, error(404, 'Eso no está aquí', hoy)
    raiz = x['_estado'].resolve()
    f = (raiz / rel).resolve()
    if raiz not in f.parents or not f.is_file():
        return 404, error(404, 'Eso no está aquí', hoy)
    comando = partes[-1][len('reporte-'):-3]
    if comando in (x.get('privados') or {}):
        return 404, error(404, 'Eso no está aquí', hoy)
    escrito = dt.datetime.fromtimestamp(f.stat().st_mtime, dt.timezone.utc).isoformat(timespec='minutes').replace('T', ' ')[:16]
    cuerpo = [f'<p class="entrada">{e(quien(x))} · <code class="cmd">{e(comando)}</code> · escrito por el motor el {e(escrito)}. '
              'Es el reporte tal como quedó en el estado del agente; nada de esto se redactó para el portal.</p>',
              '<div class="bloque">', DEL_AGENTE, md_a_html(f.read_text(encoding='utf-8')), FIN_AGENTE, '</div>']
    sigla = FAMILIA_DE.get(area)
    migas = nav(*([(f'/familia/{sigla}', nombre_familia(sigla))] if sigla and sigla != 'pmo' else []),
                (f'/agente/{area}', NOMBRE.get(area, area)), ('', ETIQUETA.get(comando, comando)))
    return 200, pagina(f'{NOMBRE.get(area, area)} · {ETIQUETA.get(comando, comando)}', "".join(cuerpo), hoy, migas,
                       f'/familia/{sigla}' if sigla and sigla != 'pmo' else f'/agente/{area}')


def pais_de(x: dict) -> str:
    """El país de la entidad de una entrada, como lo dice su configuración (entity.country)."""
    f = x.get('_config')
    try:
        cfg = json.loads(f.read_text(encoding='utf-8')) if f and f.is_file() else {}
    except (OSError, json.JSONDecodeError):
        cfg = {}
    return ((cfg.get('entity') or {}).get('country') or (cfg.get('organization') or {}).get('country') or '').upper()


NOMBRE_PAIS = {p['codigo']: p['nombre'] for p in json.loads((Path(__file__).resolve().parent / 'paises.json').read_text(encoding='utf-8'))['paises']}

# Los textos de la página de la dirección en los dos idiomas: la junta puede leerla en inglés. Lo que
# escribió cada motor —lo que vence, por ejemplo— va como lo escribió.
TD = {
    'es': {'titulo': 'La dirección', 'al': 'Al', 'de': 'de',
           'intro': 'Cada área de la dirección con lo que dejaron sus agentes: las señales abiertas, lo que ya pasó su fecha, '
                    'lo próximo que vence y cuándo calculó; cada área lleva a su resumen ejecutivo. Aquí no se recalcula nada: '
                    'cada cifra es la que escribió el motor de su agente.',
           'areas': 'áreas en el mapa', 'senales': 'señales abiertas', 'pasadas': 'con la fecha ya pasada', 'pronto': 'vencen en 30 días',
           'cab': ('Área', 'Agentes', 'Señales', 'Vencidas', 'Lo próximo que vence', 'Calculado'),
           'otras': 'y otras no publicadas', 'nopub': 'no se publican', 'primero': 'Lo primero que vence en cada área', 'paso': 'ya pasó',
           'pie': 'Para la decisión de quien la firma: cada cifra sale de los documentos que procesó su agente, y su detalle está en el '
                  'resumen de cada área y en lo que vence.', 'privadas': ' Hay señales que la configuración no publica en este portal.',
           'imprimir': 'Para llevarla al comité de dirección: imprime esta página o guárdala como PDF. El detalle: ',
           'vence': 'lo que vence', 'otro': 'English', 'todas': 'Todas las entidades', 'entidad': 'Entidad'},
    'en': {'titulo': 'The executive view', 'al': 'As of', 'de': 'of',
           'intro': 'Each area of the C-level with what its agents left: the open signals, what is past its date, what falls due next '
                    'and when it was calculated; each area leads to its executive summary. Nothing is recalculated here: every figure '
                    'is the one its agent\'s engine wrote.',
           'areas': 'areas on the map', 'senales': 'open signals', 'pasadas': 'past their date', 'pronto': 'due in 30 days',
           'cab': ('Area', 'Agents', 'Signals', 'Overdue', 'What falls due next', 'Calculated'),
           'otras': 'and others not published', 'nopub': 'not published', 'primero': 'What falls due first in each area', 'paso': 'past',
           'pie': 'For the decision of whoever signs it: every figure comes from the documents its agent processed, and the detail is '
                  'in each area\'s summary and in what falls due.', 'privadas': ' Some signals are not published on this portal by configuration.',
           'imprimir': 'To take it to the executive committee: print this page or save it as PDF. The detail: ',
           'vence': 'what falls due', 'otro': 'Español', 'todas': 'All entities', 'entidad': 'Entity'},
}


def vista_direccion(entradas: list, hoy: str, entidad: str = '', lengua: str = 'es') -> tuple:
    """La dirección: cada área del mapa en una fila —sus agentes, sus señales, lo que tiene vencido y
    lo próximo que vence, y cuándo calculó—, y lo primero que vence en cada área. Es la vista del comité
    de dirección: el nivel C abajo, sostenido por sus familias. No recalcula nada: cuenta lo que ya dejó
    el motor de cada agente, como la portada y el resumen de cada familia. Con ?entidad= se queda con una
    entidad del grupo, y con ?l=en se lee en inglés."""
    l = 'en' if lengua == 'en' else 'es'
    T = TD[l]
    nombres = sorted({x.get('nombre') for x in entradas if x.get('nombre')})
    if entidad:
        if entidad not in nombres:
            return 404, error(404, f'No hay entidad {entidad} en el mapa', hoy)
        entradas = [x for x in entradas if x.get('nombre') == entidad]
    hoy_d = hoy[:10]
    try:
        en30 = (dt.date.fromisoformat(hoy_d) + dt.timedelta(days=30)).isoformat()
    except ValueError:
        en30 = ''
    at = atencion(entradas, hoy)
    filas = pendientes_con_fecha(entradas)
    areas = areas_de(entradas)
    lineas = []
    for s_ in familias_de(entradas):
        suyas = [x for x in entradas if FAMILIA_DE.get(x['area']) == s_]
        suyos = [a for a in FAMILIAS[s_]['agentes'] if a in areas]
        mias = [f for f in filas if FAMILIA_DE.get(f[1]['area']) == s_]
        pas = sum(1 for f in mias if f[0] and f[0] < hoy_d)
        prox = next((f for f in mias if f[0] and f[0] >= hoy_d), None)
        fechas = [r['datos'].get('hoy') or r['escrito'][:10] for x in suyas for r in resultados_de(x)]
        if s_ == 'pmo':
            ult = next((ultima_pmo(x) for x in suyas if x['area'] == 'portafolio'), None) or {}
            fechas.append(ult.get('fecha') or '')
        n = at['senales'].get(s_, 0)
        senales_ = (f'{n}' + (f' <span class="cita">{T["otras"]}</span>' if s_ in at['privadas'] else '')) if n else (
            f'<span class="cita">{T["nopub"]}</span>' if s_ in at['privadas'] else '0')
        lineas.append(
            f'<tr><td><a href="/resumen/{e(s_)}"><b>{e(s_.upper())}</b></a><br><span class="cita">{e(FAMILIAS[s_]["nombre"][l])}</span></td>'
            f'<td>{e(", ".join(NOMBRE[a] for a in suyos))}</td>'
            f'<td class="n">{senales_}</td>'
            f'<td class="n{" mal" if pas else ""}">{pas}</td>'
            f'<td>' + (f'{e(prox[0])} · {e(prox[2].get("que"))}' if prox else '—') + '</td>'
            f'<td class="n">{e(max((f for f in fechas if f), default="—"))}</td></tr>')
    pasadas = [f for f in filas if f[0] and f[0] < hoy_d]
    pronto = [f for f in filas if f[0] and hoy_d <= f[0] <= en30]
    def url(ent='', lg=l):
        qs = '&'.join(x for x in (f'entidad={urllib.parse.quote(ent)}' if ent else '', 'l=en' if lg == 'en' else '') if x)
        return '/direccion' + (f'?{qs}' if qs else '')
    selector = ''
    if len(nombres) > 1 or entidad:
        selector = (f'<p class="entrada">{T["entidad"]}: ' + ' · '.join(
            [f'<b>{T["todas"]}</b>' if not entidad else f'<a href="{e(url())}">{T["todas"]}</a>'] +
            [f'<b>{e(n_)}</b>' if n_ == entidad else f'<a href="{e(url(n_))}">{e(n_)}</a>' for n_ in nombres]) + '</p>')
    cuerpo = [RESUMEN_CSS, f'<h1>{T["titulo"]}' + (f' · {e(entidad)}' if entidad else '') + '</h1>',
              f'<p class="entrada"><a href="{e(url(entidad, "es" if l == "en" else "en"))}" lang="{"es" if l == "en" else "en"}">{T["otro"]}</a></p>',
              selector,
              f'<p class="entrada"><b>{T["al"]} {e(hoy_d)}</b>. {T["intro"]}</p>',
              '<div class="ej-cifras">'
              f'<div class="cifra"><span class="n">{len(familias_de(entradas))}</span><span class="q">{T["areas"]}</span></div>'
              f'<div class="cifra"><span class="n">{sum(at["senales"].values())}</span><span class="q">{T["senales"]}</span></div>'
              f'<div class="cifra{" mala" if pasadas else ""}"><span class="n">{len(pasadas)}</span><span class="q">{T["pasadas"]}</span></div>'
              f'<div class="cifra"><span class="n">{len(pronto)}</span><span class="q">{T["pronto"]}</span></div></div>',
              '<table class="ej-ag"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in T['cab']) + '</tr></thead><tbody>', *lineas, '</tbody></table>']
    # Lo primero de cada área, no las primeras de una sola: la dirección ve todas sus áreas a la vez.
    primero, vistas = [], set()
    for f in pasadas + pronto:
        s_ = FAMILIA_DE.get(f[1]['area'])
        if s_ not in vistas:
            vistas.add(s_)
            primero.append(f)
    primero.sort(key=lambda f: f[0])
    if primero:
        cuerpo.append(f'<h2>{T["primero"]}</h2><table class="ej-ag"><tbody>')
        for fecha_, x, v, _ in primero:
            cuerpo.append(f'<tr><td class="n">{e(fecha_)}{"<br><span class=" + chr(34) + "cita" + chr(34) + ">" + T["paso"] + "</span>" if fecha_ < hoy_d else ""}</td>'
                          f'<td><b>{e((FAMILIA_DE.get(x["area"]) or "").upper())}</b> · {e(NOMBRE.get(x["area"], x["area"]))}</td>'
                          f'<td>{e(v.get("que"))}' + (f' · {e(v["caso"])}' if v.get('caso') and str(v['caso']) not in str(v.get('que')) else '') + '</td></tr>')
        cuerpo.append('</tbody></table>')
    cuerpo.append(f'<p class="ej-pie">{T["pie"]}' + (T['privadas'] if at['privadas'] else '') + '</p>'
                  f'<p class="ej-imprimir aviso">{T["imprimir"]}<a href="/vence">{T["vence"]}</a>.</p>')
    html = pagina(T['titulo'], "".join(cuerpo), hoy, nav(('', T['titulo'])), '/direccion')
    if l == 'en':
        html = html.replace('<html lang="es"', '<html lang="en"', 1)
    return 200, html


def vista_entidades(entradas: list, hoy: str) -> tuple:
    """Las entidades y los países del mapa: una holding con bancos en varios países ve en una tabla qué
    áreas tiene cada entidad y cuántas señales dejó cada una. Cuenta lo que ya escribieron los motores."""
    nombres = sorted({x.get('nombre') for x in entradas if x.get('nombre')})
    fams = familias_de(entradas)
    filas = []
    for n_ in nombres:
        suyas = [x for x in entradas if x.get('nombre') == n_]
        paises = sorted({pais_de(x) for x in suyas} - {''})
        celdas = []
        for s_ in fams:
            mias = [x for x in suyas if FAMILIA_DE.get(x['area']) == s_]
            if not mias:
                celdas.append('<td class="n">·</td>')
                continue
            k = sum(_senales(r) for x in mias for r in resultados_de(x))
            if s_ == 'pmo':
                k += sum((ultima_pmo(x) or {}).get('hallazgos') or 0 for x in mias if x['area'] == 'portafolio')
            celdas.append(f'<td class="n nw"><a href="/familia/{e(s_)}">{k}</a></td>')
        pais_txt = ', '.join(NOMBRE_PAIS.get(c, {}).get('es', c) for c in paises) or '—'
        filas.append(f'<tr><td><a href="/direccion?entidad={e(urllib.parse.quote(n_))}"><b>{e(n_)}</b></a></td>'
                     f'<td class="nw">{e(pais_txt)}</td>{"".join(celdas)}</tr>')
    por_pais = {}
    for x in entradas:
        por_pais.setdefault(pais_de(x) or '—', set()).add(x.get('nombre'))
    cuerpo = ['<p class="entrada">Cada entidad del mapa con su país, y las señales abiertas que dejó cada área sobre ella. '
              'Una entidad lleva a su vista de la dirección. Aquí no se recalcula nada: cada número es la suma de lo que '
              'escribieron los motores de sus agentes.</p>',
              '<div class="resumen">'
              f'<div class="cifra"><span class="n">{len(nombres)}</span><span class="q">entidades</span></div>'
              f'<div class="cifra"><span class="n">{len([c for c in por_pais if c != "—"])}</span><span class="q">países</span></div>'
              f'<div class="cifra"><span class="n">{len(fams)}</span><span class="q">áreas</span></div></div>',
              '<div class="bloque"><table><thead><tr><th>Entidad</th><th>País</th>'
              + ''.join(f'<th class="n">{e(s_.upper())}</th>' for s_ in fams) + '</tr></thead><tbody>', *filas, '</tbody></table></div>']
    return 200, pagina('Entidades y países', "".join(cuerpo), hoy, nav(('', 'Entidades y países')), '/entidades')


def vista_cruces(entradas: list, hoy: str) -> tuple:
    """Lo que cruza: cada caso —un proyecto, un contrato, un proveedor, un periodo— que miraron agentes
    de dos o más familias. Sale de la historia de cada agente y de lo que vence; nada se infiere por
    parecido: un caso cruza cuando dos familias escriben el mismo código."""
    h = historia(entradas)
    por_caso = {}
    for codigo, senales in h['casos'].items():
        for sig, v in senales.items():
            if v.get('agente') and not v.get('resuelta_en'):
                por_caso.setdefault(codigo, {}).setdefault(FAMILIA_DE.get(v['agente']), set()).add(v['agente'])
    for c in h['corridas']:
        if c.get('sobre') and c.get('caso'):
            por_caso.setdefault(c['sobre'], {}).setdefault(FAMILIA_DE.get(c['agente']), set()).add(c['agente'])
    for fecha_, x, v, _ in pendientes_con_fecha(entradas):
        if v.get('caso'):
            por_caso.setdefault(v['caso'], {}).setdefault(FAMILIA_DE.get(x['area']), set()).add(x['area'])
    cruces = sorted(((k, v) for k, v in por_caso.items() if len([f for f in v if f]) >= 2),
                    key=lambda kv: (-len(kv[1]), kv[0]))
    cuerpo = ['<p class="entrada">Cada caso que miraron agentes de <b>dos o más familias</b>: el contrato que la CLO vigila y '
              'la CFO paga, el proyecto que la PMO sigue y la CFO presupuesta. Un caso cruza cuando dos familias escriben '
              'el mismo código; el portal no adivina por parecido. Cada caso lleva a todo lo que se ha hecho sobre él.</p>']
    if not cruces:
        cuerpo.append('<div class="bloque"><p>Todavía ningún caso aparece en dos familias. Cruza cuando los agentes de dos áreas '
                      'nombran el mismo proyecto, contrato o proveedor con el mismo código.</p></div>')
    else:
        cuerpo += ['<div class="bloque"><table><thead><tr><th>Caso</th><th>Familias</th><th>Agentes</th></tr></thead><tbody>']
        for k, v in cruces[:300]:
            fams = [s_ for s_ in FAMILIAS if s_ in v]
            ags = sorted({a for s_ in fams for a in v[s_]}, key=lambda a: list(AGENTES).index(a) if a in AGENTES else 99)
            cuerpo.append(f'<tr><td class="nw"><a href="/caso/{e(seg(k))}">{e(k)}</a></td>'
                          f'<td>{e(" · ".join(s_.upper() for s_ in fams))}</td>'
                          f'<td>{e(", ".join(NOMBRE.get(a, a) for a in ags))}</td></tr>')
        cuerpo.append('</tbody></table></div>')
    return 200, pagina('Lo que cruza', "".join(cuerpo), hoy, nav(('', 'Lo que cruza')), '/cruces')


def vista_vence(entradas: list, hoy: str) -> tuple:
    """Lo que vence: lo que cada motor dejó con fecha y sin cumplir, de todas las familias. El
    portal solo junta las listas y las ordena por fecha; quién las calculó y cuándo va en cada fila."""
    filas = pendientes_con_fecha(entradas)
    cuerpo = ['<p class="entrada">Lo pendiente que tiene fecha, de todos los agentes del mapa: vencimientos y '
              'preavisos de contratos, obligaciones de cumplimiento, tareas del cierre, requerimientos del '
              'auditor, el próximo comité. <b>Cada motor calculó lo suyo</b> en la fecha que dice la última '
              'columna; el portal solo junta las listas y las ordena.</p>']
    if not filas:
        cuerpo.append('<div class="bloque"><p>Ningún agente del mapa ha dejado nada con fecha todavía.</p></div>')
    else:
        # Lo que ya pasó su fecha va marcado y contado arriba: es lo primero que alguien busca.
        hoy_d = hoy[:10]
        at = atencion(entradas, hoy)
        pasadas, pronto = at['pasadas'], at['pronto']
        cuerpo.append('<div class="resumen">'
                      f'<div class="cifra{" mala" if pasadas else ""}"><span class="n">{pasadas}</span>'
                      f'<span class="q">con la fecha ya pasada</span></div>'
                      f'<div class="cifra"><span class="n">{pronto}</span><span class="q">en los próximos 30 días</span></div>'
                      f'<div class="cifra"><span class="n">{len(filas)}</span><span class="q">en total</span></div></div>'
                      f'<p class="aviso">Las fechas se comparan con hoy, {e(hoy_d)}. El estado de cada fila es el que '
                      f'dejó su motor el día que calculó: una fila «en plazo» con la fecha ya pasada pide que el '
                      f'agente vuelva a correr.</p>')
        varias = len({x.get('nombre') for _, x, _, _ in filas if x.get('nombre')}) > 1
        cuerpo += ['<div class="bloque"><table><thead><tr><th>Fecha</th><th>Agente</th><th>Qué</th><th>Caso</th>'
                   '<th>Estado</th><th>Calculado</th></tr></thead><tbody>']
        for fecha_, x, v, escrito in filas[:400]:
            caso = v.get('caso')
            pasada = bool(fecha_ and fecha_ < hoy_d)
            estado_ = v.get("estado") or "—"
            # El estado es el que dejó el motor el día que calculó; la fecha se compara con hoy.
            tono = ' mal' if estado_ in ('vencida', 'vencido', 'sin responder', 'cumplida sin evidencia') else ''
            cuerpo.append(f'<tr{" class=" + chr(34) + "pasada" + chr(34) if pasada else ""}>'
                          f'<td class="nw">{e(fecha_)}{"<span class=" + chr(34) + "cita" + chr(34) + ">ya pasó</span>" if pasada else ""}</td>'
                          f'<td><a href="/agente/{e(x["area"])}">{e(quien(x) if varias else NOMBRE.get(x["area"], x["area"]))}</a></td>'
                          f'<td>{e(v.get("que"))}' + (f'<span class="cita"><code class="cmd">{e(v["comando"])}</code></span>' if v.get("comando") else '') + '</td>'
                          '<td class="nw">' + (f'<a href="/caso/{e(seg(caso))}">{e(caso)}</a>' if caso else '—') + '</td>'
                          f'<td><span class="est{tono}">{e(estado_)}</span></td>'
                          f'<td class="nw">{e((escrito or "")[:10]) or "configuración"}</td></tr>')
        cuerpo.append('</tbody></table></div>')
        if len(filas) > 400:
            cuerpo.append(f'<p class="entrada">Se muestran 400 de {len(filas)}.</p>')
    return 200, pagina('Lo que vence', "".join(cuerpo), hoy, nav(('', 'Lo que vence')), '/vence')


def tokens(n: int) -> str:
    """Una cifra de tokens como se lee: 5,1 M; 820 mil; 640."""
    if n >= 1_000_000:
        return f'{n / 1e6:.1f} M'.replace('.', ',')
    if n >= 1_000:
        return f'{round(n / 1e3)} mil'
    return str(n)


ID_AGENTE = {a["id"]: a for a in REGISTRO["agentes"]}


def quien_consume(ag: str, en_mapa: set = frozenset()) -> str:
    """El agente, con enlace a su página si está en el mapa; el setup de una familia y Rostrum, con su nombre."""
    if ag == 'familia':
        return 'El setup de la familia'
    if ag == 'rostrum':
        return 'Rostrum'
    a = ID_AGENTE.get(ag)
    if not a:
        return e(ag)
    nombre = f'<a href="/agente/{e(a["area"])}">{e(a["nombre"])}</a>' if a["area"] in en_mapa else e(a["nombre"])
    return f'{nombre} · {e(a["rol"]["es"])}'


AVISO_CACHE = ('<p class="aviso">La mayor parte es <b>lectura de caché</b>: el contexto que Claude vuelve a leer en '
               'cada paso de un comando. Se cobra a una fracción del precio de la entrada —la décima parte en la '
               '<a href="https://docs.claude.com/en/docs/build-with-claude/prompt-caching">API de Anthropic</a>—, '
               'pero en un plan con límite de uso cuenta igual. La salida es lo que el agente escribió.</p>')


def _miles(t: str) -> int | None:
    """«731 mil» o «1,2 M», como lo escribe eficiencia.json, en tokens."""
    m = re.match(r'^\s*([\d.,]+)\s*(mil|M)\s*$', str(t or ''))
    if not m:
        return None
    n = float(m.group(1).replace('.', '').replace(',', '.'))
    return round(n * (1000 if m.group(2) == 'mil' else 1_000_000))


def seccion_eficiencia() -> str:
    """La eficiencia de cada familia (decisión 0039): cada palanca, con lo que costaba el comando antes y lo que
    costó en la ronda que la midió. Sale de eficiencia.json de cada familia, por scripts/consumo_pruebas.py."""
    ef = consumo.pruebas().get('eficiencia') or {}
    filas, medidas = [], 0
    for s_ in sorted(ef, key=lambda k: list(FAMILIAS).index(k) if k in FAMILIAS else 99):
        for p in ef[s_].get('palancas') or []:
            a_, d_ = _miles(p.get('antes')), _miles(p.get('despues'))
            baja = f'−{round(100 * (a_ - d_) / a_)} %' if a_ and d_ is not None and d_ < a_ else '—'
            medidas += d_ is not None
            donde = (p.get('medido_en') or '').replace('ronda-', 'ronda ').replace('/', ' · ')
            filas.append(f'<tr><td><b>{e(s_.upper())}</b></td><td><code class="cmd largo">{e(p.get("comando"))}</code></td>'
                         f'<td>{e((p.get("que") or {}).get("es"))}</td><td class="num">{e(p.get("antes") or "—")}</td>'
                         f'<td class="num">{e(p.get("despues") or "—")}</td><td class="num">{baja}</td>'
                         f'<td>{e(donde) if donde else "se mide en la próxima ronda"}</td></tr>')
    if not filas:
        return ''
    return ('<h2>La eficiencia</h2><p class="entrada">Cada familia tiene una línea base de costo por comando y no sube '
            'sin una razón escrita (decisión 0039); ninguna ronda de prueba se arma sobre una familia sin optimizar '
            '(decisión 0041). Cada palanca dice qué cambió, lo que costaba el comando antes —su mediana en la línea '
            f'base— y lo que costó en la ronda que la midió. <b>{medidas} de {len(filas)}</b> palancas ya están medidas.</p>'
            '<div class="bloque"><table><caption>Las palancas</caption><thead><tr><th>Familia</th><th>Comandos</th>'
            '<th>Qué cambió</th><th class="num">Antes</th><th class="num">Después</th><th class="num">Baja</th>'
            '<th>Medido en</th></tr></thead><tbody>' + ''.join(filas) + '</tbody></table></div>')


def vista_consumo(raiz: Path | None, medir_si: bool, hoy: str, entradas: list | None = None) -> tuple:
    """Los tokens de cada familia y de cada agente. Arriba, los de esta organización, que salen de
    las sesiones de Claude Code de la carpeta de trabajo y solo con un sí de la persona; abajo, lo que
    cuesta cada comando en las rondas de prueba, para tener con qué comparar. Rostrum no guarda nada:
    cuenta cada vez que se abre la página."""
    en_mapa = {x['area'] for x in entradas or []}
    cuerpo = ['<p class="entrada">Cuántos tokens usa cada familia y cada agente. Los de esta organización salen de '
              'las sesiones de Claude Code que corrieron en su carpeta de trabajo: de cada respuesta se toma su uso '
              'y el comando que la pidió, <b>nunca el texto de la conversación</b>. Los de las pruebas salen de las '
              'rondas publicadas con los agentes.</p>', '<h2>En esta organización</h2>']
    if raiz is None:
        cuerpo.append('<div class="bloque"><p>Se mide con el mapa de Rostrum: levántalo con '
                      '<code class="cmd largo">/criterio-server:server-start</code> después de '
                      '<code class="cmd largo">/criterio-server:server-setup</code>.</p></div>')
    elif not medir_si:
        cuerpo.append('<div class="bloque"><p>No se está midiendo: hace falta tu sí, porque las sesiones son tuyas. '
                      '<code class="cmd largo">/criterio-server:server-setup</code> lo pregunta, o directamente:</p>'
                      '<p><code class="cmd largo">python3 "${CLAUDE_PLUGIN_ROOT}/scripts/mapa.py" consumo --si --raiz &lt;carpeta de trabajo&gt;</code></p>'
                      '<p>Se mide en este equipo, sobre las sesiones de Claude Code. Las de Cowork corren en la nube '
                      'y no quedan aquí.</p></div>')
    else:
        m = consumo.medir(raiz)
        fam = consumo.por_familia(m)
        if not m['agentes']:
            cuerpo.append('<div class="bloque"><p>Todavía no hay sesiones de Claude Code con comandos de Criterio en '
                          f'{ruta_completa(raiz)}.</p></div>')
        else:
            total = sum(x['total'] for x in fam.values())
            salida = sum(x['salida'] for x in fam.values())
            corr = sum(x['corridas'] for x in fam.values())
            cuerpo.append('<div class="resumen">'
                          f'<div class="cifra"><span class="n">{tokens(total)}</span><span class="q">tokens con Criterio</span></div>'
                          f'<div class="cifra"><span class="n">{tokens(salida)}</span><span class="q">de ellos, escritos por los agentes</span></div>'
                          f'<div class="cifra"><span class="n">{corr}</span><span class="q">comandos pedidos</span></div>'
                          f'<div class="cifra"><span class="n">{m["sesiones"]}</span><span class="q">sesiones, del {e(m["desde"])} al {e(m["hasta"])}</span></div></div>')
            cuerpo.append('<div class="bloque"><table><caption>Por familia</caption><thead><tr><th>Familia</th>'
                          '<th class="num">Comandos</th><th class="num">Total</th><th class="num">Salida</th>'
                          '<th class="num">Lectura de caché</th></tr></thead><tbody>')
            for s_, x in sorted(fam.items(), key=lambda kv: -kv[1]['total']):
                nombre = 'Rostrum' if s_ == 'rostrum' else f'{s_.upper()} · {FAMILIAS[s_]["nombre"]["es"]}' if s_ in FAMILIAS else s_
                cuerpo.append(f'<tr><td>{e(nombre)}</td><td class="num">{x["corridas"]}</td><td class="num">{tokens(x["total"])}</td>'
                              f'<td class="num">{tokens(x["salida"])}</td><td class="num">{tokens(x["cache_lectura"])}</td></tr>')
            cuerpo.append('</tbody></table></div>')
            ref = consumo.pruebas()['agentes']
            cuerpo.append('<div class="bloque"><table><caption>Por agente y comando</caption><thead><tr><th>Agente</th>'
                          '<th>Comando</th><th class="num">Veces</th><th class="num">Total</th><th class="num">Por vez</th>'
                          '<th class="num">En las pruebas</th></tr></thead><tbody>')
            for ag, a in sorted(m['agentes'].items(), key=lambda kv: (kv[1]['familia'], -kv[1]['total']['total'])):
                for cmd, x in sorted(a['comandos'].items(), key=lambda kv: -kv[1]['total']):
                    r = ((ref.get(ag) or {}).get('comandos') or {}).get(cmd)
                    vez = tokens(round(x['total'] / x['corridas'])) if x['corridas'] else '—'
                    cuerpo.append(f'<tr><td>{quien_consume(ag, en_mapa)}</td><td>{e(ETIQUETA.get(cmd, cmd))}'
                                  f'<span class="cita"><code class="cmd largo">{e(cmd)}</code></span></td>'
                                  f'<td class="num">{x["corridas"]}</td><td class="num">{tokens(x["total"])}</td>'
                                  f'<td class="num">{vez}</td><td class="num">{tokens(r["mediana"]) if r else "—"}</td></tr>')
            cuerpo.append('</tbody></table></div>')
            if m['fuera']['total']:
                cuerpo.append(f'<p class="aviso">Fuera de los comandos de Criterio, en la misma carpeta: '
                              f'{tokens(m["fuera"]["total"])} tokens. No se cuentan a ningún agente.</p>')
            cuerpo.append('<p class="aviso">Una sesión se cuenta al último comando de Criterio que se pidió en ella, '
                          'hasta el siguiente: lo que la persona escribe después en sus palabras sigue siendo de ese agente.</p>')
    ref = consumo.pruebas()['agentes']
    cuerpo.append(seccion_eficiencia())
    cuerpo.append('<h2>En las pruebas</h2><p class="entrada">Lo que costó cada comando en las rondas con los agentes, '
                  'sobre material sintético: la mediana y el máximo de las veces que corrió. <b>Una pasada</b> es la '
                  'suma de las medianas de los comandos que corrieron en las rondas.</p>')
    for s_ in [f["sigla"] for f in REGISTRO["familias"]]:
        suyos = [(ag, x) for ag, x in ref.items() if x['familia'] == s_]
        if not suyos:
            continue
        cuerpo.append(f'<div class="bloque"><table><caption>{e(s_.upper())} · {e(FAMILIAS[s_]["nombre"]["es"])}</caption>'
                      '<thead><tr><th>Agente</th><th>Comando</th><th class="num">Veces</th><th class="num">Mediana</th>'
                      '<th class="num">Máximo</th><th class="num">Pasos</th></tr></thead><tbody>')
        for ag, x in suyos:
            for cmd, c in sorted(x['comandos'].items(), key=lambda kv: -kv[1]['mediana']):
                cuerpo.append(f'<tr><td>{quien_consume(ag, en_mapa)}</td><td>{e(ETIQUETA.get(cmd, cmd))}'
                              f'<span class="cita"><code class="cmd largo">{e(cmd)}</code></span></td>'
                              f'<td class="num">{c["corridas"]}</td><td class="num">{tokens(c["mediana"])}</td>'
                              f'<td class="num">{tokens(c["maximo"])}</td><td class="num">{c["mediana_turnos"]}</td></tr>')
            cuerpo.append(f'<tr class="total"><td>{quien_consume(ag, en_mapa)}</td><td>Una pasada</td><td></td>'
                          f'<td class="num"><b>{tokens(x["pasada"])}</b></td><td></td><td></td></tr>')
        cuerpo.append('</tbody></table></div>')
    cuerpo.append(AVISO_CACHE)
    return 200, pagina('El consumo', "".join(cuerpo), hoy, nav(('', 'El consumo')), '/consumo')


def recibida(registro: dict, hoy: str) -> str:
    cuerpo = f"""<span class="ante">Petición recibida</span>
<h1>Queda anotada</h1>
<p class="pie-cab">{e(registro['id'])}</p>
<div class="bloque info">
<h2 class="t">Qué pasa ahora</h2>
<p>El agente la toma en su próxima corrida. <strong>No hay nadie del otro lado
respondiendo en este momento</strong>, y decirlo es más honesto que un «en breve
te contactamos».</p>
<p>Si es urgente, el camino sigue siendo el de siempre: la persona responsable.</p>
{'<p><strong>Una decisión no apaga ninguna señal.</strong> Queda junto a ella en el portal, con tu nombre y la fecha; el agente la acusa y dice qué documento la formaliza —el acta o la aprobación—, y la señal se resuelve cuando ese documento llega a su motor.</p>' if registro.get('asunto') == 'decidir' else ''}
<p><a href="/peticiones">Ver todas las peticiones</a>.</p>
</div>
<div class="decision"><p class="p">{e(ASUNTOS.get(registro['asunto'], registro['asunto']))}</p>
<dl><dt>Para</dt><dd>{e(registro.get('para') or '—')}</dd><dt>Caso</dt><dd>{e(registro['proyecto'] or '—')}</dd>
<dt>Quién pregunta</dt><dd>{e(registro['de'] or 'no lo dijo')}</dd>
<dt>Qué necesita</dt><dd>{e(registro['texto']) or '<em>en blanco</em>'}</dd></dl></div>"""
    return pagina('Petición recibida', cuerpo, hoy, nav(('', 'Petición recibida')))


def error(codigo: int, que: str, hoy: str) -> str:
    cuerpo = f"""<span class="ante">{codigo}</span>
<h1>{e(que)}</h1>
<p class="pie-cab">Este portal solo sirve lo que los agentes ya escribieron. No busca nada más
ni ejecuta nada.</p>
<p>Puedes volver a la <a href="/">portada</a>, ver <a href="/corridas">todas las corridas</a>
o, si buscabas algo con fecha, <a href="/vence">lo que vence</a>.</p>"""
    return pagina(f'{codigo} · {que}', cuerpo, hoy, nav(('', 'No está aquí')))


# ---------------------------------------------------------------- el servidor

SEGURO = re.compile(r'^[A-Za-z0-9._-]+$')
# Un caso puede ser un producto con nombre —«tarjeta débito», «despacho de flota»—: letras
# de cualquier alfabeto, espacios, punto y guion; nunca una barra ni «..» (ronda 4).
CASO = re.compile(r'^(?!.*\.\.)[\w .-]+$')


# ---------------------------------------------------------------- tu avance (intención 0004)
#
# Lo que la organización ya consiguió con Criterio, de un vistazo: las señales que abre y resuelve cada familia,
# lo que vence, cuánto trabajan los agentes y cuánto cuesta. Todo sale de lo que Rostrum ya guarda; aquí solo se
# cuenta y se ordena, y nada sale del equipo. Cada gráfica lleva su tabla, para el lector de pantalla y para imprimir.

SERIE_A, SERIE_B = informe.ORO, informe.INFO      # abiertas · resueltas (y, en el consumo, por encima · por debajo)


def _mes(fecha: str) -> str:
    return (fecha or '')[:7]


def _meses_hasta(hoy: str, n: int = 6) -> list:
    a, m = int(hoy[:4]), int(hoy[5:7])
    out = []
    for _ in range(n):
        out.append(f'{a:04d}-{m:02d}')
        m -= 1
        if not m:
            a, m = a - 1, 12
    return out[::-1]


def avance(entradas: list, evidencia: Path, raiz: Path | None, medir_si: bool, hoy: str) -> dict:
    """Las cifras de «Tu avance». Cada una sale de una función que ya usa otra página de Rostrum."""
    hoy = hoy[:10]
    d_hoy = dt.date.fromisoformat(hoy)
    hace30 = (d_hoy - dt.timedelta(days=30)).isoformat()
    at = atencion(entradas, hoy)
    h = historia(entradas)
    meses = _meses_hasta(hoy)
    abiertas_mes, resueltas_mes = {m: 0 for m in meses}, {m: 0 for m in meses}
    dias, resueltas30, por_fam = [], 0, {}
    for senales in h['casos'].values():
        for x in senales.values():
            s_ = FAMILIA_DE.get(x.get('agente') or '', '')
            f_ = por_fam.setdefault(s_, {'abiertas': 0, 'resueltas': 0})
            if _mes(x.get('primera')) in abiertas_mes:
                abiertas_mes[_mes(x['primera'])] += 1
                f_['abiertas'] += 1
            if x.get('resuelta_en'):
                if _mes(x['resuelta_en']) in resueltas_mes:
                    resueltas_mes[_mes(x['resuelta_en'])] += 1
                    f_['resueltas'] += 1
                if x['resuelta_en'] >= hace30:
                    resueltas30 += 1
                try:
                    dias.append((dt.date.fromisoformat(x['resuelta_en']) - dt.date.fromisoformat(x['primera'])).days)
                except (TypeError, ValueError):
                    pass
    hace7 = (d_hoy - dt.timedelta(days=7)).isoformat()
    nuevas7 = sum(1 for ss in h['casos'].values() for x in ss.values() if (x.get('primera') or '') >= hace7 and x.get('corridas', 1) >= 1
                  and len(h['corridas']) > 1)
    resueltas7 = sum(1 for ss in h['casos'].values() for x in ss.values() if (x.get('resuelta_en') or '') >= hace7)
    dias.sort()
    mediana = (dias[len(dias) // 2] if len(dias) % 2 else (dias[len(dias) // 2 - 1] + dias[len(dias) // 2]) / 2) if dias else None
    # Lo que vence: lo vencido, lo de los próximos 30 días y lo próximo de cada familia.
    proximo = {}
    for fecha_, x, v, _ in pendientes_con_fecha(entradas):
        s_ = FAMILIA_DE.get(x['area'])
        if fecha_ and fecha_ >= hoy and s_ not in proximo:
            proximo[s_] = (fecha_, x, v)
    # El uso: corridas por semana (las últimas 8), documentos procesados y los comandos más usados.
    todas = indice(evidencia, entradas)
    lunes = d_hoy - dt.timedelta(days=d_hoy.weekday())
    semanas = [(lunes - dt.timedelta(weeks=k)).isoformat() for k in range(7, -1, -1)]
    por_semana = {s: 0 for s in semanas}
    comandos, corridas30 = {}, 0
    for c in todas:
        f_ = (c.get('inicio') or c.get('fecha') or '')[:10]
        try:
            d_ = dt.date.fromisoformat(f_)
        except ValueError:
            continue
        sem = (d_ - dt.timedelta(days=d_.weekday())).isoformat()
        if sem in por_semana:
            por_semana[sem] += 1
        if f_ >= hace30:
            corridas30 += 1
        clave = (c.get('agente') or '', c.get('comando') or '')
        comandos[clave] = comandos.get(clave, 0) + 1
    documentos = sum((c.get('documentos') or 0) for c in h['corridas'] if (c.get('fecha') or '') >= hace30)
    # La eficiencia: con el sí, los tokens de esta organización contra la mediana de las pruebas.
    ref = consumo.pruebas().get('agentes') or {}
    contra = []
    if raiz is not None and medir_si:
        m = consumo.medir(raiz)
        for ag, a in (m.get('agentes') or {}).items():
            for cmd, x in (a.get('comandos') or {}).items():
                r = ((ref.get(ag) or {}).get('comandos') or {}).get(cmd)
                if r and x.get('corridas') and r.get('mediana'):
                    vez = x['total'] / x['corridas']
                    contra.append((ag, cmd, round(vez), r['mediana'], round(100 * (vez - r['mediana']) / r['mediana'])))
        contra.sort(key=lambda z: -abs(z[4]))
    return {'hoy': hoy, 'senales': at['senales'], 'privadas': at['privadas'], 'abiertas': sum(at['senales'].values()),
            'meses': meses, 'abiertas_mes': [abiertas_mes[m] for m in meses], 'resueltas_mes': [resueltas_mes[m] for m in meses],
            'resueltas30': resueltas30, 'mediana_dias': mediana, 'comparable': len(h['corridas']) > 1,
            'nuevas7': nuevas7, 'resueltas7': resueltas7, 'ultima': max((c.get('fecha') or '' for c in h['corridas']), default=''),
            'peticiones': at['peticiones'], 'por_familia': por_fam, 'historia': bool(h['casos']),
            'pasadas': at['pasadas'], 'pronto': at['pronto'], 'proximo': proximo,
            'semanas': semanas, 'por_semana': [por_semana[s] for s in semanas], 'corridas30': corridas30,
            'documentos30': documentos, 'comandos': sorted(comandos.items(), key=lambda kv: -kv[1])[:8],
            'medir': bool(raiz is not None and medir_si), 'contra': contra[:10],
            'pasadas_pruebas': {ag: (x.get('pasada') or 0) for ag, x in ref.items()}}


MESES_ES = ('ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic')


def _etq_mes(m: str) -> str:
    return f'{MESES_ES[int(m[5:7]) - 1]} {m[2:4]}'


def grafica_barras(etiquetas: list, series: list, titulo: str, alto: int = 210) -> str:
    """Barras agrupadas en SVG: una o dos series, con su leyenda, la cifra de la última barra de cada serie y la
    línea base. `series` es [(nombre, color, valores)]. Las barras crecen desde la base con la punta redondeada."""
    ancho, izq, abajo, arriba = 360, 30, 28, 34 if len(series) > 1 else 16
    tope = max([1] + [v for _, _, vs in series for v in vs])
    paso = 10 ** max(0, len(str(tope)) - 1)
    tope = -(-tope // paso) * paso
    alto_util = alto - abajo - arriba
    n, k = len(etiquetas), len(series)
    grupo = (ancho - izq) / n
    barra = min(28, (grupo - 14) / k - 2)
    out = [f'<svg class="graf" viewBox="0 0 {ancho} {alto}" role="img" aria-label="{e(titulo)}"><title>{e(titulo)}</title>']
    for t in (0, tope / 2, tope):
        y = arriba + alto_util * (1 - t / tope)
        out.append(f'<line x1="{izq}" x2="{ancho}" y1="{y:.1f}" y2="{y:.1f}" stroke="{informe.FILETE_SUAVE}" stroke-width="1"/>'
                   f'<text x="{izq - 6}" y="{y + 4:.1f}" text-anchor="end" class="eje">{t:g}</text>')
    for i, etq in enumerate(etiquetas):
        x0 = izq + i * grupo + (grupo - (k * barra + (k - 1) * 2)) / 2
        for j, (_, color, vs) in enumerate(series):
            v = vs[i]
            hb = alto_util * v / tope
            x = x0 + j * (barra + 2)
            y = arriba + alto_util - hb
            if hb:
                r = min(4, hb, barra / 2)
                out.append(f'<path d="M{x:.1f} {arriba + alto_util:.1f} V{y + r:.1f} Q{x:.1f} {y:.1f} {x + r:.1f} {y:.1f} '
                           f'H{x + barra - r:.1f} Q{x + barra:.1f} {y:.1f} {x + barra:.1f} {y + r:.1f} V{arriba + alto_util:.1f} Z" fill="{color}"/>')
            if i == n - 1:
                out.append(f'<text x="{x + barra / 2:.1f}" y="{y - 5:.1f}" text-anchor="middle" class="val">{v:g}</text>')
        out.append(f'<text x="{izq + i * grupo + grupo / 2:.1f}" y="{alto - 9}" text-anchor="middle" class="eje">{e(etq)}</text>')
    out.append(f'<line x1="{izq}" x2="{ancho}" y1="{arriba + alto_util:.1f}" y2="{arriba + alto_util:.1f}" stroke="{informe.APAGADO}" stroke-width="1.2"/>')
    if k > 1:
        lx = izq
        for nombre, color, _ in series:
            out.append(f'<rect x="{lx}" y="6" width="12" height="12" rx="3" fill="{color}"/>'
                       f'<text x="{lx + 18}" y="16" class="ley">{e(nombre)}</text>')
            lx += 30 + 8 * len(nombre)
    out.append('</svg>')
    return ''.join(out)


def grafica_contra(filas: list, titulo: str) -> str:
    """El costo de cada comando contra la mediana de las pruebas: barras que salen de una línea en el cero, a la
    derecha si cuesta más, a la izquierda si cuesta menos, con su porcentaje."""
    ancho, fila, izq = 360, 46, 8
    alto = 14 + fila * len(filas)
    medio = ancho / 2
    tope = max([10] + [abs(p) for *_, p in filas])
    out = [f'<svg class="graf" viewBox="0 0 {ancho} {alto}" role="img" aria-label="{e(titulo)}"><title>{e(titulo)}</title>']
    for i, (ag, cmd, _, _, p) in enumerate(filas):
        y = 10 + i * fila
        largo = (ancho / 2 - 60) * abs(p) / tope
        x = medio if p >= 0 else medio - largo
        out.append(f'<text x="{izq}" y="{y + 10}" class="eje">{e(NOMBRE.get(ag, ag))} · {e(cmd)}</text>')
        if largo:
            out.append(f'<rect x="{x:.1f}" y="{y + 18}" width="{max(largo, 2):.1f}" height="14" rx="3" fill="{SERIE_A if p > 0 else SERIE_B}"/>')
        tx = medio + largo + 6 if p >= 0 else medio - largo - 6
        out.append(f'<text x="{tx:.1f}" y="{y + 30}" text-anchor="{"start" if p >= 0 else "end"}" class="val">{p:+d} %</text>')
    out.append(f'<line x1="{medio}" x2="{medio}" y1="16" y2="{alto - 4}" stroke="{informe.APAGADO}" stroke-width="1.2"/></svg>')
    return ''.join(out)


AVANCE_CSS = f"""<style>
.widgets{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:18px;margin:18px 0}}
.widget{{background:{informe.PANEL_ALTO};border:1px solid {informe.FILETE};border-radius:10px;padding:18px 20px}}
.widget h2{{margin:0 0 4px;font-size:1.15rem}}
.widget .grande{{font-size:2.3rem;font-weight:700;color:{informe.TINTA};line-height:1.1}}
.widget .que{{color:{informe.CUERPO};font-size:.98rem;margin:2px 0 10px}}
.widget .tres{{display:flex;flex-wrap:wrap;gap:18px;margin:6px 0 12px}}
.widget .tres div{{min-width:110px}} .widget .tres b{{display:block;font-size:1.5rem;color:{informe.TINTA}}}
.graf{{width:100%;height:auto;display:block;margin:6px 0}}
.graf .eje{{font-size:12px;fill:{informe.CUERPO}}} .graf .val{{font-size:13px;font-weight:700;fill:{informe.TINTA}}}
.graf .ley{{font-size:13px;fill:{informe.CUERPO}}}
.widget details{{margin-top:8px}} .widget summary{{cursor:pointer;color:{informe.ORO};font-weight:600;padding:6px 0}}
.widget .falta{{color:{informe.CUERPO};background:{informe.PANEL};border-radius:8px;padding:10px 12px;margin:8px 0}}
.parte ol{{list-style:none;margin:8px 0 22px;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}}
.parte a{{display:block;min-height:44px;background:{informe.TINTA};color:#f5f4ef;border-radius:14px;padding:16px 18px;text-decoration:none}}
.parte a:hover,.parte a:focus-visible{{outline:3px solid {informe.ORO};outline-offset:2px}}
.parte .t{{display:block;color:#d9bf86;font-size:.82rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase}}
.parte .n{{display:block;font-size:2.6rem;font-weight:700;line-height:1.1;margin:4px 0}}
.parte .q{{display:block;font-size:1rem;line-height:1.4}}
.avance-franja{{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:baseline;margin:6px 0 16px}}
@media print{{.widget{{break-inside:avoid}} .widget details{{display:block}} .widget details > *{{display:block}}}}
</style>"""


def _tabla(cabeza: list, filas: list, rotulo: str = 'Ver los datos en una tabla') -> str:
    return (f'<details><summary>{e(rotulo)}</summary><div class="bloque"><table><thead><tr>'
            + ''.join(f'<th>{e(c)}</th>' for c in cabeza) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{e(v)}</td>' for v in f) + '</tr>' for f in filas)
            + '</tbody></table></div></details>')


def parte(a: dict) -> str:
    """El parte: tres frases para leer en el celular antes de entrar a un comité. Qué cambió, qué te necesita y qué
    sigue, cada una con su cifra y su enlace. No es un tablero: es lo que alguien te diría en el pasillo."""
    if a['comparable']:
        cambio = (a['resueltas7'], f'señales resueltas en la última semana, y {a["nuevas7"]} nuevas', '/cambios')
    else:
        cambio = (a['abiertas'], 'señales abiertas: con la segunda corrida de cada agente se ve cuáles se resuelven',
                  '#w-senales')
    necesita = a['pasadas'] + a['peticiones']
    partes = [('Qué cambió', *cambio),
              ('Qué te necesita', necesita,
               'con la fecha ya pasada' + (f', y {a["peticiones"]} preguntas sin responder' if a['peticiones'] else ''),
               '/vence')]
    if a['proximo']:
        s_, (f_, x, v) = min(a['proximo'].items(), key=lambda kv: kv[1][0])
        partes.append(('Qué sigue', f_[8:10] + '/' + f_[5:7], (v.get('que') or '', nombre_familia(s_)), '/vence'))
    else:
        partes.append(('Qué sigue', '—', 'ningún agente dejó nada con fecha', '/vence'))
    return ('<section class="parte" aria-labelledby="t-parte"><h2 id="t-parte" class="ante">El parte de hoy</h2><ol>'
            + ''.join(f'<li><a href="{r}"><span class="t">{e(t)}</span><span class="n">{e(str(n))}</span>'
                      f'<span class="q">{(DEL_AGENTE + e(q[0]) + FIN_AGENTE + " · " + e(q[1])) if isinstance(q, tuple) else e(q)}</span>'
                      '</a></li>' for t, n, q, r in partes)
            + '</ol></section>')


def vista_avance(entradas: list, evidencia: Path, raiz: Path | None, medir_si: bool, hoy: str) -> tuple:
    a = avance(entradas, evidencia, raiz, medir_si, hoy)
    w = []
    # 1 · Las señales.
    senales = [f'<section class="widget" aria-labelledby="w-senales"><h2 id="w-senales">Las señales</h2>',
               f'<div class="tres"><div><b>{a["abiertas"]}</b>abiertas hoy</div>'
               + (f'<div><b>{a["resueltas30"]}</b>resueltas en 30 días</div>' if a['comparable'] else '')
               + (f'<div><b>{"%g" % a["mediana_dias"]}</b>días, en mediana, para resolver una</div>' if a['mediana_dias'] is not None else '')
               + '</div>']
    if a['comparable']:
        senales.append(grafica_barras([_etq_mes(m) for m in a['meses']],
                                      [('Abiertas', SERIE_A, a['abiertas_mes']), ('Resueltas', SERIE_B, a['resueltas_mes'])],
                                      'Señales abiertas y resueltas por mes'))
        senales.append(_tabla(['Mes', 'Abiertas', 'Resueltas'],
                              [(_etq_mes(m), x, y) for m, x, y in zip(a['meses'], a['abiertas_mes'], a['resueltas_mes'])]))
    else:
        senales.append('<p class="falta">La serie mes a mes aparece cuando los agentes registren su segunda corrida: una señal se '
                       'resuelve el día de la primera corrida que ya no la encuentra.</p>')
    senales.append(_tabla(['Familia', 'Abiertas hoy'], [(nombre_familia(s_), n) for s_, n in a['senales'].items() if s_],
                          'Las abiertas de cada familia'))
    senales.append('</section>')
    w.append(''.join(senales))
    # 2 · Lo que vence.
    vence = [f'<section class="widget" aria-labelledby="w-vence"><h2 id="w-vence">Lo que vence</h2>',
             f'<div class="tres"><div><b>{a["pasadas"]}</b>con la fecha ya pasada</div><div><b>{a["pronto"]}</b>en los próximos 30 días</div></div>']
    if a['proximo']:
        vence.append('<p class="que">Lo próximo de cada familia:</p><div class="bloque"><table><thead><tr><th>Fecha</th><th>Familia</th>'
                     '<th>Qué</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td class="nw">{e(f_)}</td><td>{e(nombre_familia(s_))}</td><td>{DEL_AGENTE}{e(v.get("que"))}{FIN_AGENTE}</td></tr>'
                               for s_, (f_, x, v) in sorted(a['proximo'].items(), key=lambda kv: kv[1][0]))
                     + '</tbody></table></div><p><a href="/vence">Todo lo que vence</a></p>')
    else:
        vence.append('<p class="falta">Ningún agente ha dejado nada con fecha todavía.</p>')
    vence.append('</section>')
    w.append(''.join(vence))
    # 3 · El uso de los agentes.
    uso = [f'<section class="widget" aria-labelledby="w-uso"><h2 id="w-uso">El uso de los agentes</h2>',
           f'<div class="tres"><div><b>{a["corridas30"]}</b>corridas en 30 días</div><div><b>{a["documentos30"]}</b>documentos procesados en 30 días</div></div>']
    if any(a['por_semana']):
        uso.append(grafica_barras([s[5:].replace('-', '/') for s in a['semanas']], [('Corridas', SERIE_A, a['por_semana'])],
                                  'Corridas por semana, las últimas ocho'))
        uso.append(_tabla(['Semana que empieza', 'Corridas'], list(zip(a['semanas'], a['por_semana']))))
    else:
        uso.append('<p class="falta">Ninguna corrida en las últimas ocho semanas: cada comando que corre deja la suya.</p>')
    if a['comandos']:
        uso.append('<p class="que">Lo que más se usa:</p><div class="bloque"><table><thead><tr><th>Agente</th><th>Comando</th>'
                   '<th class="num">Corridas</th></tr></thead><tbody>'
                   + ''.join(f'<tr><td>{e(NOMBRE.get(ag, ag))}</td><td>{e(ETIQUETA.get(cmd, cmd))}</td><td class="num">{n}</td></tr>'
                             for (ag, cmd), n in a['comandos'])
                   + '</tbody></table></div><p><a href="/corridas">Todas las corridas</a></p>')
    uso.append('</section>')
    w.append(''.join(uso))
    # 4 · La eficiencia y el consumo.
    ef = ['<section class="widget" aria-labelledby="w-consumo"><h2 id="w-consumo">La eficiencia y el consumo</h2>']
    if a['contra']:
        mejor = sum(1 for *_, p in a['contra'] if p <= 0)
        ef.append(f'<div class="tres"><div><b>{mejor} de {len(a["contra"])}</b>comandos cuestan lo mismo o menos que en las pruebas</div></div>')
        ef.append(grafica_contra(a['contra'], 'El costo de cada comando contra la mediana de las pruebas'))
        ef.append(_tabla(['Agente', 'Comando', 'Tokens por vez', 'Mediana de las pruebas', 'Diferencia'],
                         [(NOMBRE.get(ag, ag), cmd, tokens(v), tokens(r), f'{p:+d} %') for ag, cmd, v, r, p in a['contra']]))
    elif a['medir']:
        ef.append('<p class="falta">Todavía no hay sesiones de Claude Code con comandos de Criterio en esta carpeta.</p>')
    else:
        ef.append('<p class="falta">No se está midiendo: hace falta tu sí, porque las sesiones son tuyas. '
                  '<code class="cmd largo">/criterio-server:server-setup</code> lo pregunta.</p>')
    ef.append('<p><a href="/consumo">El consumo y las palancas de cada familia</a></p></section>')
    w.append(''.join(ef))
    cuerpo = [AVANCE_CSS, parte(a), '<h2 id="detalle">El detalle</h2>',
              '<p class="entrada">Las señales que se abren y se resuelven, lo que vence, cuánto trabajan los agentes y cuánto '
              'cuesta. Todo sale de lo que los agentes ya escribieron en este equipo: aquí solo se cuenta, y nada sale de él.</p>',
              '<div class="widgets">', *w, '</div>',
              '<p class="aviso"><strong>En el celular:</strong> abre esta página y, en el menú del navegador, elige '
              '«Añadir a pantalla de inicio». Queda como una app que abre aquí. Llega solo si el celular está en la red '
              'de la organización, o en su VPN: Rostrum no publica nada hacia afuera.</p>']
    return 200, pagina('Tu avance', ''.join(cuerpo), hoy, nav(('', 'Tu avance')), '/avance')


# ---------------------------------------------------------------- el idioma de Rostrum
#
# Rostrum se lee en español o en inglés. El idioma sale, en este orden, de `?l=es|en` (y queda en una
# galleta para las páginas siguientes), de la configuración del mapa (`language`), del idioma en que
# escriben todos los agentes (`report.language`) y de CRITERIO_IDIOMA. La plantilla es la española, como en
# los motores: la página se arma una vez y, al servirla en inglés, cada texto de Rostrum se cambia por el
# suyo de `rostrum-ingles.json`. Lo que escribió un agente —un reporte, el nombre de una entidad, el texto
# de una señal en su informe— va en el idioma de su configuración: es evidencia y no se traduce al
# servirla. Lo revisa tests/criterio-server/idioma_rostrum.py.
LENGUAS = ('es', 'en')
# Lo que escribió un agente, marcado en la página: al servirla en inglés no se toca.
DEL_AGENTE, FIN_AGENTE = '<!--agente-->', '<!--/agente-->'
_CAT = json.loads((Path(__file__).resolve().parent / 'rostrum-ingles.json').read_text(encoding='utf-8'))
EN = dict(_CAT.get('familias') or {})
EN.update(_CAT.get('mensajes') or {})
# Los países, con su nombre en inglés desde paises.json.
EN.update({n['es']: n['en'] for n in NOMBRE_PAIS.values() if isinstance(n, dict) and n.get('en')})
# Lo que no se traduce porque no es una frase: un comando, un archivo, una ruta, una sigla, un código.
NEUTRO = re.compile(r'^(?:/[\w.-]+(?::[\w.-]+)?|[a-z0-9]+(?:[-_.:][a-z0-9]+)+|[A-Z0-9 &+/·.-]{1,12}|'
                    r'[\w./{}$"<>-]+\.(?:py|json|md|csv|html|xlsx|pdf)|'
                    r'python\S* .*|https?://\S+|[\s.,:%+/×-]*\d[\d\s.,:%+/×-]*[A-Za-z]{0,3}|'
                    r'[\w.{}-]+/|[\w.{}]*_|_?[A-Z_]+\.txt|FP&(?:amp;)?A)$')
NUMERO = re.compile(r'\d+(?:[.,:/\-]\d+)*')
FALTAN_EN: set = set()


def _propios() -> list:
    """Los nombres propios, que no se traducen: van como {0}, {1}… dentro de la frase."""
    n = {a['nombre'] for a in REGISTRO['agentes']} | {a['id'] for a in REGISTRO['agentes']}
    n |= {'Rostrum', 'Criterio', 'Claude', 'Claude Code'}
    if 'Manejador' in globals():
        n |= {x.get('nombre') for x in Manejador.entradas if x.get('nombre')}
        if Manejador.organizacion:
            n.add(Manejador.organizacion)
    return sorted((x for x in n if x), key=len, reverse=True)


def molde(t: str, comillas: bool = False) -> tuple:
    """El texto con sus cifras y sus nombres propios como {0}, {1}…, y la lista de lo que se sacó. Con
    `comillas`, también lo que va entre «»: lo que alguien escribió, como lo que se busca."""
    vals = []
    patron = re.compile(('«[^»]*»|' if comillas else '') + r'(?<![\w])(?:' +
                        '|'.join(re.escape(x) for x in _propios()) + r')(?![\w])|' + NUMERO.pattern)

    def cambio(m):
        vals.append(m.group(0))
        return '{' + str(len(vals) - 1) + '}'
    return patron.sub(cambio, t), vals


_EN_MOLDES: dict = {}
_EN_VALORES: set = set()


def _moldes() -> dict:
    if not _EN_MOLDES:
        _EN_MOLDES.update({es: en for es, en in EN.items() if '{' in es})
    return _EN_MOLDES


def _buscar(x: str):
    """La traducción de un texto entero, o None."""
    if not x or NEUTRO.match(x) or NEUTRO.match(re.sub(r'\{\d+\}', 'X', molde(x)[0]).strip()):
        return x
    if x in EN:
        return EN[x]
    borde = re.match(r'^([\s.,:;·—(]+)?(.*?)([\s.,:;·—)]+)?$', x)
    if borde and (borde.group(1) or borde.group(3)) and borde.group(2) and borde.group(2) != x:
        y = _buscar(borde.group(2))
        if y is not None:
            return (borde.group(1) or '') + y + (borde.group(3) or '')
    cuenta = re.match(r'^(.*\S) \((\d+)\)$', x)
    if cuenta:
        y = _buscar(cuenta.group(1))
        return None if y is None else f'{y} ({cuenta.group(2)})'
    if x[0].islower() and (x[0].upper() + x[1:]) in EN:
        # «la tecnología», en minúscula dentro de una frase: su traducción, también en minúscula.
        y = EN[x[0].upper() + x[1:]]
        return y[0].lower() + y[1:] if y[:2] != y[:2].upper() else y
    for comillas in (False, True):
        m, vals = molde(x, comillas)
        p = EN.get(m) or _moldes().get(m)
        if p is not None:
            try:
                return p.format(*vals)
            except (IndexError, KeyError, ValueError):
                return None
    return None


SEPARADORES = (' · ', '; ', ': ', ' — ', ', ')


def partes_de(t: str):
    """Una línea armada de partes —«Clara · el cierre · Rostrum», «El resultado: Riesgo, Monto»—: el primer
    separador que tiene y sus partes. Sin separador, None."""
    for sep in SEPARADORES:
        if sep in t:
            return sep, (t.split(sep, 1) if sep in (': ', ' — ') else t.split(sep))
    return None


def en_ingles(t: str) -> str:
    """Un texto de Rostrum en inglés. Sin traducción, queda como está y se anota en FALTAN_EN. Una línea
    armada se traduce parte por parte; la parte sin traducción es de un agente o un nombre, y va como está."""
    limpio = ' '.join(t.split())
    r = _buscar(limpio)
    if r is not None:
        return r if limpio else t
    pd = partes_de(limpio)
    if pd:
        sep, partes = pd
        nuevas = [_buscar(x) for x in partes]
        # Una lista —columnas, señales— se traduce solo si cada elemento tiene la suya: una coma dentro de
        # una frase no la parte en pedazos.
        lista = sep in (', ', '; ')
        if (all(n is not None for n in nuevas) if lista else any(n is not None for n in nuevas)):
            return sep.join(n if n is not None else (en_ingles(x) if partes_de(x) else x)
                            for n, x in zip(nuevas, partes))
    if len(FALTAN_EN) < 2000:
        FALTAN_EN.add(limpio)
    return t


BORDES = ' .,:;·—()'


def valores_en() -> set:
    """Lo que Rostrum escribe en inglés: la puerta del idioma lo reconoce como traducido."""
    if not _EN_VALORES:
        _EN_VALORES.update(EN.values())
        _EN_VALORES.update(_CAT.get('neutros') or [])
        for v in TD['en'].values():
            _EN_VALORES.update(v if isinstance(v, tuple) else [v])
        # Como aparece en la página: sin la puntuación de los bordes, y en minúscula dentro de una frase.
        for v in list(_EN_VALORES):
            if isinstance(v, str) and v:
                w = v.strip(BORDES)
                _EN_VALORES.update({w, w[:1].lower() + w[1:]})
    return _EN_VALORES


def sin_traducir(t: str) -> bool:
    """Para la puerta: un texto de Rostrum que, en la página en inglés, no es inglés de Rostrum."""
    limpio = re.sub(r' \(\d+\)$', '', ' '.join(t.split())).strip(BORDES)
    v = valores_en()
    if limpio in v or NEUTRO.match(limpio):
        return False
    m, _ = molde(limpio, True)
    if m in v or molde(limpio)[0] in v or m.strip('{}0123456789 ·:,.()') == '' \
            or NEUTRO.match(re.sub(r'\{\d+\}', 'X', m).strip()):
        return False
    # Una frase en inglés armada de un molde: se reconoce por su molde en inglés.
    for en in _moldes().values():
        if '{' in en and re.fullmatch(re.sub(r'\\\{\d+\\\}', '.+?', re.escape(en)), limpio):
            return False
    return True


TEXTO_ATRIB = re.compile(r'\b(title|aria-label|placeholder|alt|value)="([^"]*)"')
LETRAS = re.compile(r'[A-Za-zÁÉÍÓÚáéíóúÑñ]{3,}')
# Dentro de estos elementos no cabe un <span>: su texto va sin marcar.
SIN_SPAN = ('title', 'option', 'textarea', 'script', 'style')


def traducir(html_: str, lengua: str, solo_menu: bool = False, datos: str = 'es') -> str:
    """La página en el idioma pedido. En español, tal cual. `solo_menu`: una página que escribió un agente,
    de la que solo el menú y el pie de Rostrum son de Rostrum. `datos`: el idioma en que escriben los agentes.
    En inglés, lo que va en el idioma de los agentes —lo que escribieron, y lo que Rostrum no traduce— lleva
    su `lang`, para que el lector de pantalla lo lea con su voz (WCAG 3.1.2)."""
    if lengua != 'en':
        return html_
    if solo_menu:
        def parte(m):
            return traducir(m.group(0), 'en', datos=datos)
        return re.sub(r'<header class="lado">.*?</header>|<p class="idioma">.*?</p>', parte, html_, flags=re.S)
    html_ = html_.replace('<html lang="es"', '<html lang="en"', 1)
    trozos = re.split(r'(<!--.*?-->|<[^>]+>)', html_, flags=re.S)
    fuera, agente, abierto = 0, 0, ''
    marcar = datos != 'en'

    def con_lang(texto):
        if not marcar or abierto in SIN_SPAN or not LETRAS.search(texto) or NEUTRO.match(' '.join(texto.split())):
            return texto
        izq = texto[:len(texto) - len(texto.lstrip())]
        der = texto[len(texto.rstrip()):]
        return f'{izq}<span lang="{datos}">{texto.strip()}</span>{der}'
    for i, t in enumerate(trozos):
        if t == DEL_AGENTE:
            agente += 1
            continue
        if t == FIN_AGENTE:
            agente = max(0, agente - 1)
            continue
        if t.startswith('<!--'):
            continue
        if t.startswith('<'):
            low = t[:8].lower()
            etiqueta_ = re.match(r'<([a-zA-Z0-9]+)', t)
            if etiqueta_:
                abierto = etiqueta_.group(1).lower()
            if low.startswith('<script') or low.startswith('<style'):
                fuera += 1
            elif low.startswith('</scrip') or low.startswith('</style'):
                fuera = max(0, fuera - 1)
            elif not fuera and not agente and ('="' in t) and not t.startswith('</'):
                def atr(m):
                    if m.group(1) == 'value' and 'type="submit"' not in t and 'type="button"' not in t:
                        return m.group(0)
                    v = html.unescape(m.group(2))
                    return f'{m.group(1)}="{e(en_ingles(v))}"' if v.strip() else m.group(0)
                trozos[i] = TEXTO_ATRIB.sub(atr, t)
            continue
        if fuera or not t.strip():
            continue
        if agente:
            trozos[i] = con_lang(t)
            continue
        crudo = html.unescape(t)
        nuevo = en_ingles(crudo)
        if nuevo != crudo:
            izq = t[:len(t) - len(t.lstrip())]
            der = t[len(t.rstrip()):]
            trozos[i] = izq + e(nuevo) + der
        else:
            trozos[i] = con_lang(t)
    return ''.join(trozos)


def lengua_de_agentes(entradas: list) -> str | None:
    """Sin idioma en el mapa, el de los informes de los agentes (`report.language`): si todos escriben en
    inglés, Rostrum abre en inglés."""
    vistas = set()
    for x in entradas:
        try:
            c = json.loads(Path(x.get('_config') or '').read_text(encoding='utf-8'))
        except (OSError, ValueError, TypeError):
            continue
        vistas.add(((c.get('report') or {}).get('language') or 'es')[:2])
    return 'en' if vistas == {'en'} else None


def selector_idioma(ruta: str, consulta: str, lengua: str) -> str:
    """El enlace al otro idioma, en el menú: la misma página, con `l=`."""
    otra = 'es' if lengua == 'en' else 'en'
    q = [(k, v) for k, v in urllib.parse.parse_qsl(consulta) if k != 'l'] + [('l', otra)]
    texto = 'Español' if otra == 'es' else 'English'
    return (f'<p class="idioma"><a href="{e(ruta + "?" + urllib.parse.urlencode(q))}" lang="{otra}" '
            f'hreflang="{otra}">{texto}</a></p>')


class Manejador(BaseHTTPRequestHandler):
    server_version = 'criterio-server'
    sys_version = ''
    # Lo que se sirve es el mapa: una entrada por agente e instancia, con su estado. Sin mapa, la
    # familia PMO como antes (`entradas_legado`). El informe y el estado de la PMO salen de su entrada.
    entradas: list = []
    evidencia: Path = Path('.criterio/corridas')
    organizacion: str = ''
    callado: bool = False
    raiz: Path | None = None        # la carpeta de trabajo, cuando hay mapa
    medir_consumo: bool = False     # el sí de la persona para medir desde sus sesiones
    lengua: str = 'es'              # el idioma de la configuración; `?l=` y la galleta mandan sobre él
    lengua_datos: str = 'es'        # el idioma en que escriben los agentes del mapa
    l: str = 'es'                   # el de esta petición
    _galleta: str = ''

    @property
    def pmo(self) -> dict:
        return next((x for x in self.entradas if x['area'] == 'portafolio'), {})

    @property
    def informe_dir(self) -> Path:
        return self.pmo.get('_informe') or Path('/nonexistent-informe')

    @property
    def estado(self) -> Path:
        return self.pmo.get('_estado') or Path('/nonexistent-estado')

    def todas(self) -> list:
        return indice(self.evidencia, self.entradas)

    # --- utilidades -----------------------------------------------------
    def log_message(self, formato, *args):   # una línea por visita, sin ruido
        if not self.callado:
            sys.stderr.write(f"{self.address_string()} · {formato % args}\n")

    def responder(self, codigo, cuerpo: bytes, tipo='text/html; charset=utf-8'):
        self.send_response(codigo)
        self.send_header('Content-Type', tipo)
        self.send_header('Content-Length', str(len(cuerpo)))
        # El informe lleva datos de proyectos. Que no se quede en caches intermedios.
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        if self._galleta:
            self.send_header('Set-Cookie', self._galleta)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(cuerpo)

    def idioma(self):
        """El idioma de esta petición: `?l=`, que queda en la galleta; la galleta; la configuración."""
        u = urllib.parse.urlparse(self.path)
        pedido = (urllib.parse.parse_qs(u.query).get('l') or [''])[0][:2].lower()
        galleta = re.search(r'(?:^|;\s*)rostrum_l=(es|en)\b', self.headers.get('Cookie') or '')
        self._galleta = ''
        if pedido in LENGUAS:
            self.l = pedido
            self._galleta = f'rostrum_l={pedido}; Path=/; SameSite=Lax; Max-Age=31536000'
        else:
            self.l = galleta.group(1) if galleta else self.lengua
        return self.l

    def html(self, codigo, texto, solo_menu=False):
        # Toda página servida lleva el árbol entero, calculado al servir: el estado y el
        # rastro cambian mientras el servidor corre.
        if '<!--ARBOL ' in texto:
            texto = rellenar_arbol(texto, self.todas(), self.entradas, self.hoy())
        # El otro idioma, arriba del menú: la misma página.
        u = urllib.parse.urlparse(self.path)
        if '<input type="checkbox" id="menu"' in texto:
            texto = texto.replace('<input type="checkbox" id="menu"',
                                  selector_idioma(u.path or '/', u.query, self.l) + '<input type="checkbox" id="menu"', 1)
        texto = traducir(texto, self.l, solo_menu, self.lengua_datos)
        # El símbolo de Criterio en la pestaña: las páginas del informe traen un ícono vacío,
        # porque se abren también desde el disco; servidas, son de Rostrum.
        texto = texto.replace('<link rel="icon" href="data:,">', f'<link rel="icon" href="{ICONO}">{CELULAR}', 1)
        self.responder(codigo, texto.encode('utf-8'))

    def hoy(self):
        return dt.date.today().isoformat()

    def archivo(self, nombre):
        """Sirve un archivo del informe, y solo del informe."""
        if not SEGURO.match(nombre):
            self.html(404, error(404, 'Eso no está aquí', self.hoy()))
            return
        ruta = (self.informe_dir / nombre).resolve()
        raiz = self.informe_dir.resolve()
        if raiz not in ruta.parents or not ruta.is_file():
            self.html(404, error(404, 'Eso no está aquí', self.hoy()))
            return
        # El árbol se inyecta **al servir**, no se escribe en el archivo. `informe.py`
        # produce páginas que tienen que abrirse desde el disco, comprimidas o impresas,
        # y ahí no hay servidor que sirva `/corridas`: un menú con enlaces muertos es
        # peor que ninguno. Pero servidas sí lo llevan, porque un árbol que aparece en
        # unas páginas y desaparece en otras deja al lector sin saber dónde está.
        crudo = ruta.read_bytes()
        if nombre.endswith('.html'):
            try:
                activa = ALIAS_INVERSO.get(nombre) or ('/productos' if nombre.startswith('producto-') else '/proyectos')
                self.html(200, con_arbol(crudo.decode('utf-8'), activa), solo_menu=True)
                return
            except UnicodeDecodeError:
                pass
        self.responder(200, crudo)

    # --- rutas ----------------------------------------------------------
    def do_HEAD(self):
        self.do_GET()

    def a(self, archivo):
        """Redirige a un archivo del informe. Ver el comentario de ALIAS."""
        if not SEGURO.match(archivo) or not (self.informe_dir / archivo).is_file():
            self.html(404, error(404, 'Eso no está aquí', self.hoy()))
            return
        self.send_response(302)
        self.send_header('Location', '/' + archivo)
        self.send_header('Content-Length', '0')
        self.end_headers()

    def do_GET(self):
        self.idioma()
        ruta = urllib.parse.urlparse(self.path).path.rstrip('/') or '/'
        if ruta == '/':
            self.html(200, portada(frescura(self.informe_dir, self.estado, self.entradas), self.hoy(),
                                   self.organizacion, self.entradas))
        elif ruta in ALIAS:
            self.a(ALIAS[ruta])
        elif ruta.startswith('/p/'):
            self.a(ruta[3:] + '.html')
        elif ruta.startswith('/producto/'):
            self.a('producto-' + ruta[len('/producto/'):] + '.html')
        elif ruta == '/corridas':
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            agente = (q.get('agente') or [''])[0]
            que = (q.get('que') or [''])[0]
            caso = (q.get('caso') or [''])[0]
            h = historia(self.entradas)
            self.html(200, corridas(self.todas(), h, self.hoy(),
                                    agente, que, caso))
        elif ruta == '/arrastres':
            self.html(200, arrastres(historia(self.entradas), self.hoy(), self.entradas))
        elif ruta.startswith('/agente/'):
            self.html(*vista_agente(self.todas(), ruta[len('/agente/'):], self.hoy(), self.entradas))
        elif ruta.startswith('/familia/'):
            self.html(*vista_familia(self.entradas, ruta[len('/familia/'):], self.hoy()))
        elif ruta == '/direccion':
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            self.html(*vista_direccion(self.entradas, self.hoy(), (q.get('entidad') or [''])[0], self.l))
        elif ruta == '/entidades':
            self.html(*vista_entidades(self.entradas, self.hoy()))
        elif ruta == '/cruces':
            self.html(*vista_cruces(self.entradas, self.hoy()))
        elif ruta == '/vence':
            self.html(*vista_vence(self.entradas, self.hoy()))
        elif ruta == '/salud':
            self.responder(200, salud(self.entradas), 'application/json')
        elif ruta == '/manifest.webmanifest':
            self.responder(200, manifiesto(self.l), 'application/manifest+json')
        elif ruta in ('/icono-180.png', '/icono-512.png'):
            self.responder(200, (Path(__file__).parent / ('rostrum' + ruta.replace('/', '-'))).read_bytes(), 'image/png')
        elif ruta == '/avance':
            self.html(*vista_avance(self.entradas, self.evidencia, self.raiz, self.medir_consumo, self.hoy()))
        elif ruta == '/consumo':
            self.html(*vista_consumo(self.raiz, self.medir_consumo, self.hoy(), self.entradas))
        elif ruta.startswith('/resumen/'):
            self.html(*vista_resumen(self.entradas, ruta[len('/resumen/'):], self.hoy()))
        elif ruta.startswith('/reporte/'):
            partes = [urllib.parse.unquote(x) for x in ruta.split('/')[2:]]
            if len(partes) >= 3 and SEGURO.match(partes[0]) and CASO.match(partes[1]):
                self.html(*vista_reporte(self.entradas, partes[0], partes[1], '/'.join(partes[2:]), self.hoy()))
            else:
                self.html(404, error(404, 'Eso no está aquí', self.hoy()))
        elif ruta.startswith('/caso/'):
            codigo = urllib.parse.unquote(ruta[len('/caso/'):])
            if not CASO.match(codigo):
                self.html(404, error(404, 'Eso no está aquí', self.hoy()))
            else:
                self.html(*vista_caso(self.todas(), historia(self.entradas),
                                      self.informe_dir, codigo, self.hoy(), self.entradas))
        elif ruta.startswith('/corrida/'):
            partes = [urllib.parse.unquote(x) for x in ruta.split('/')[2:]]
            if len(partes) == 2 and all(SEGURO.match(x) for x in partes):
                # La página de la corrida es del arnés: en inglés, solo el menú.
                self.html(*vista_rastro(self.evidencia, partes[0], partes[1], self.hoy(),
                                        (privados_de(self.entradas).get(partes[0]) or {}).get('comandos', set())),
                          solo_menu=True)
            elif len(partes) == 3 and SEGURO.match(partes[0]) and CASO.match(partes[1]) \
                    and SEGURO.match(partes[2]):
                self.html(*vista_corrida(self.entradas, partes[0], partes[1], partes[2], self.hoy()))
            else:
                self.html(404, error(404, 'Eso no está aquí', self.hoy()))
        elif ruta.startswith('/historia/'):
            h = historia(self.entradas)
            self.html(*linea_de_tiempo(h, urllib.parse.unquote(ruta[len('/historia/'):]), self.hoy(),
                                       self.informe_dir))
        elif ruta == '/corte':
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            snaps = sorted(x.stem for x in (self.estado / 'snapshots').glob('*.json'))
            a = (q.get('a') or [snaps[-2] if len(snaps) > 1 else ''])[0]
            b = (q.get('b') or [snaps[-1] if snaps else ''])[0]
            if not a or not b:
                # Con un solo corte no hay nada que comparar, y no es un error: es la
                # primera corrida. El árbol enlaza aquí siempre (ronda 2: 404 en las
                # cuatro industrias desde el menú).
                uno = f' el del {e(snaps[-1])}' if snaps else ' ninguno todavía'
                self.html(200, pagina('Qué cambió entre dos cortes',
                    f'<p class="entrada">Hay un solo corte:{uno}. La comparación campo por '
                    'campo aparece cuando la próxima corrida deje el segundo.</p>'
                    + AVISO_HISTORIA, self.hoy(), nav(), '/corte'))
            else:
                self.html(*corte(self.estado, a, b, self.hoy()))
        elif ruta == '/peticiones':
            self.html(*vista_peticiones(self.entradas, self.hoy()))
        elif ruta == '/insumos':
            self.html(*vista_insumos(self.entradas, self.hoy()))
        elif ruta == '/cambios':
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            self.html(*vista_cambios(self.entradas, self.hoy(), (q.get('desde') or [''])[0], (q.get('hasta') or [''])[0]))
        elif ruta == '/buscar':
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            self.html(*vista_buscar(self.entradas, self.hoy(), (q.get('q') or [''])[0]))
        elif ruta == '/estado.json':
            cuerpo = json.dumps(frescura(self.informe_dir, self.estado, self.entradas),
                                ensure_ascii=False, indent=2).encode('utf-8')
            self.responder(200, cuerpo, 'application/json; charset=utf-8')
        elif ruta.endswith('.html'):
            # Las páginas tal como `informe.py` las escribió. Es lo que los enlaces
            # entre páginas usan, y `archivo` comprueba que no se salga de la carpeta.
            self.archivo(ruta.lstrip('/'))
        else:
            self.html(404, error(404, 'Eso no está aquí', self.hoy()))

    def do_POST(self):
        self.idioma()
        ruta = urllib.parse.urlparse(self.path).path.rstrip('/') or '/'
        if ruta != '/peticion':
            self.html(404, error(404, 'Eso no está aquí', self.hoy()))
            return
        try:
            largo = int(self.headers.get('Content-Length') or 0)
        except ValueError:
            largo = -1
        if largo < 0 or largo > TOPE_PETICION:
            self.html(413, error(413, 'Eso es demasiado largo para una petición',
                                 self.hoy()))
            return
        crudo = self.rfile.read(largo).decode('utf-8', 'replace')
        campos = {k: v[0] for k, v in urllib.parse.parse_qs(crudo).items()}
        # La petición va al estado del agente que se eligió; sin elegir, al de la PMO si está, o al
        # primero del mapa. A un destino que no está en el mapa no se escribe.
        para = (campos.get('para') or '').strip()
        destino = next((x for x in self.entradas if x['id'] == para), None) if para else \
            (self.pmo or next(iter(self.entradas), None))
        if destino is None or destino.get('_estado') is None:
            self.html(404, error(404, 'Ese agente no está en este portal', self.hoy()))
            return
        registro = guardar_peticion(destino['_estado'], dict(campos, para=quien(destino),
                                                             agente=ROBOT_DE.get(destino['area'], '')))
        olvidar()   # la petición se ve ya en la portada y en /peticiones, no en veinte segundos
        self.html(200, recibida(registro, self.hoy()))


def arrancar(entradas: list, host: str, puerto: int, org: str = '', evidencia: Path = None,
             raiz: Path | None = None, medir_consumo: bool = False, lengua: str = 'es') -> int:
    Manejador.entradas = entradas
    Manejador.lengua = lengua if lengua in LENGUAS else 'es'
    Manejador.lengua_datos = lengua_de_agentes(entradas) or 'es'
    Manejador.raiz, Manejador.medir_consumo = raiz, medir_consumo
    Manejador.evidencia = evidencia or Path('.criterio') / 'corridas'
    Manejador.organizacion = org
    for x in entradas:
        if x.get('_estado') is not None and x['_estado'].is_dir():
            buzon(x['_estado']).mkdir(parents=True, exist_ok=True)
    pmo = next((x for x in entradas if x['area'] == 'portafolio'), None)
    fr = frescura(pmo['_informe'] if pmo and pmo.get('_informe') else Path('/nonexistent-informe'),
                  pmo['_estado'] if pmo else Path('/nonexistent-estado'), entradas)

    if pmo and fr['informe_generado'] is None:
        print('Aviso: no hay informe de la PMO en su carpeta. La portada lo va a decir.\n'
              '       Corre primero:  /criterio-portfolio:portfolio-report html\n')
    sin_estado = [x['id'] for x in entradas if not (x.get('_estado') and x['_estado'].is_dir())]
    if sin_estado:
        print(f'Aviso: sin estado todavía: {", ".join(sin_estado)}. Se sirven cuando el agente corra.\n')

    with ThreadingHTTPServer((host, puerto), Manejador) as srv:
        real = srv.server_address[1]
        print(f'Rostrum · Criterio · {org or "sirviendo"} · {len(entradas)} agentes e instancias en el mapa')
        print(f'  Portada         http://{host}:{real}/')
        if pmo:
            print(f'  Informes PMO    http://{host}:{real}/pmo')
            print(f'  Comité          http://{host}:{real}/decisiones')
            print(f'  Proyectos       http://{host}:{real}/proyectos'
                  f'   ({len(fr["proyectos"])})')
            print(f'  Productos       http://{host}:{real}/productos'
                  f'   ({len(fr["productos"])})')
        for s in familias_de(entradas):
            if s != 'pmo':
                print(f'  {"Familia " + s.upper():<15} http://{host}:{real}/familia/{s}')
        if any(s != 'pmo' for s in familias_de(entradas)):
            print(f'  Lo que vence    http://{host}:{real}/vence')
        print(f'  Corridas        http://{host}:{real}/corridas'
              f'   ({len(indice(Manejador.evidencia, entradas))})')
        print(f'  Frescura        http://{host}:{real}/estado.json')
        if host not in ('127.0.0.1', 'localhost', '::1'):
            print()
            print('  ATENCIÓN: escuchando fuera de este equipo y SIN AUTENTICACIÓN.')
            print('  Cualquiera que alcance este puerto ve todo lo que está en el mapa.')
            print('  Publícalo únicamente detrás del control de acceso de tu organización.')
        print('\n  Ctrl-C para parar. No escribe ninguna ficha.\n')
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print('\nParado.')
    return 0


# ---------------------------------------------------------------- comprobarse

def selftest() -> int:
    """Lo que este servidor puede romper sin que nadie lo note.

    Dos cosas, y ninguna se ve mirando la pantalla: que sirva un archivo que no
    es del informe, y que la cola de peticiones toque algo que no es suyo.
    """
    import http.client
    import tempfile
    import threading

    fallas = []

    def ok(que, real, esperado):
        if real != esperado:
            fallas.append(f'{que}: {real!r} en vez de {esperado!r}')
        print(f'{"  ok  " if real == esperado else " FALLA"} {que}')

    tmp = Path(tempfile.mkdtemp())
    inf, est = tmp / 'informe', tmp / 'estado'
    inf.mkdir(); (est / 'records').mkdir(parents=True)
    # Con historia, para que las tres vistas se ejerciten de verdad y no solo existan.
    # Dos cortes con un campo distinto entre ellos, y dos corridas con una señal que se
    # arrastra: es el mínimo con el que las tres páginas tienen algo que decir.
    (est / 'snapshots').mkdir(parents=True, exist_ok=True)
    (est / 'snapshots' / '2026-08-31.json').write_text(json.dumps(
        {'projects': {'PRY-001': {'declared.status': 'verde', 'plan.end_date': '2026-06-30'}}}),
        encoding='utf-8')
    (est / 'snapshots' / '2026-09-07.json').write_text(json.dumps(
        {'projects': {'PRY-001': {'declared.status': 'verde', 'plan.end_date': '2026-09-30'}}}),
        encoding='utf-8')
    (est / 'corridas').mkdir(parents=True, exist_ok=True)
    (est / 'corridas' / '2026-08-31-sweep-1.md').write_text(
        '# Corrida del 2026-08-31 · sweep\n\n| Señal | Hallazgos |\n|---|---:|\n| `silent` | 1 |\n\n'
        'la primera\n\n## Lo que produjo\n\nUn proyecto en silencio.\n', encoding='utf-8')
    (est / 'corridas.json').write_text(json.dumps([
        {'id': '2026-08-31-sweep-1', 'salida': True,
         'que': 'sweep', 'fecha': '2026-08-31', 'proyectos': 1, 'documentos': 4,
         'segundos': 2, 'hallazgos': 2, 'por_senal': {'silent': 1, 'variance_time': 1},
         'por_caso': {'PRY-001': ['silent', 'variance_time']}, 'nota': 'la primera'},
        {'que': 'report', 'fecha': '2026-09-07', 'proyectos': 1, 'documentos': 5,
         'segundos': 3, 'hallazgos': 1, 'por_senal': {'variance_time': 1},
         'por_caso': {'PRY-001': ['variance_time']}, 'nota': 'el silencio se resolvió'}]),
        encoding='utf-8')
    for nombre, texto in (('index', 'pmo'), ('decisiones', 'decisiones'),
                          ('proyectos', 'listado de proyectos'),
                          ('productos', 'listado de productos'),
                          ('PRY-001', 'uno'), ('producto-cuenta-transaccional', 'la cuenta')):
        # Páginas completas, como las que `informe.py` escribe de verdad. Con fragmentos
        # el injerto del árbol no tenía dónde agarrarse y la comprobación pasaba en falso.
        (inf / f'{nombre}.html').write_text(
            informe.pagina(texto, f'<h1>{texto}</h1>', '2026-09-28'), encoding='utf-8')
    (est / 'records' / 'PRY-001.json').write_text('{"identity":{}}', encoding='utf-8')
    (tmp / 'secreto.txt').write_text('no debe salir', encoding='utf-8')

    Manejador.entradas, Manejador.callado = entradas_legado(inf, est), True
    # La evidencia del arnés también va al temporal: sin esto el selftest lee las
    # corridas reales de `.criterio/corridas/` del repositorio y cuenta lo que no puso.
    Manejador.evidencia = tmp / 'evidencia'
    Manejador.organizacion = 'Banco del Selftest'
    srv = ThreadingHTTPServer(('127.0.0.1', 0), Manejador)
    hilo = threading.Thread(target=srv.serve_forever, daemon=True); hilo.start()
    puerto = srv.server_address[1]

    def pedir(ruta, metodo='GET', cuerpo=None, galleta=None):
        c = http.client.HTTPConnection('127.0.0.1', puerto, timeout=5)
        cab = {'Content-Type': 'application/x-www-form-urlencoded'} if cuerpo else {}
        if galleta:
            cab['Cookie'] = galleta
        c.request(metodo, ruta, cuerpo, cab)
        r = c.getresponse(); datos = r.read().decode('utf-8', 'replace')
        destino = r.getheader('Location'); c.close()
        return (r.status, datos, destino) if destino else (r.status, datos)

    def seguir(ruta):
        """Pide una ruta amable, sigue el 302 y devuelve lo que aterriza.

        Comprueba las dos cosas a la vez: que redirija, y que el archivo al que
        redirige exista. Una redirección a una página que no está es un 404 con
        un rodeo.
        """
        r = pedir(ruta)
        if len(r) != 3 or r[0] != 302:
            return (r[0], f'no redirigió: {r[0]}')
        cod, cuerpo = pedir(r[2])[:2]
        return (cod, cuerpo.strip())

    try:
        portada_html = pedir('/')[1]
        ok('la portada responde', pedir('/')[0], 200)
        ok('la portada nombra las tres secciones',
           all(x in portada_html for x in ('/pmo', '/proyectos', '/productos')), True)
        ok('la portada dice de quién es', 'Banco del Selftest' in portada_html, True)

        # Tu avance (intención 0004): las cifras, contra la historia de arriba. «silent» se abrió el 31-ago y se
        # resolvió el 7-sep (7 días); «variance_time» sigue abierta.
        av = avance(Manejador.entradas, Manejador.evidencia, None, False, '2026-09-10')
        ok('tu avance: hay con qué comparar', av['comparable'], True)
        ok('tu avance: las abiertas y resueltas por mes',
           (dict(zip(av['meses'], av['abiertas_mes'])).get('2026-08'), dict(zip(av['meses'], av['resueltas_mes'])).get('2026-09')),
           (2, 1))
        ok('tu avance: la mediana para resolver y lo de la semana', (av['mediana_dias'], av['resueltas7']), (7, 1))
        cod, av_html = pedir('/avance')
        ok('tu avance responde con su parte y sus cuatro widgets',
           (cod, 'El parte de hoy' in av_html, all(f'id="w-{w}"' in av_html for w in ('senales', 'vence', 'uso', 'consumo'))),
           (200, True, True))
        ok('cada gráfica lleva su tabla', av_html.count('<svg class="graf"') <= av_html.count('Ver los datos en una tabla'), True)
        cod, sal = pedir('/salud')
        ok('la salud responde a la plataforma sin decir de quién es',
           (cod, json.loads(sal).get('estado'), 'Selftest' in sal, bool(json.loads(sal).get('rostrum'))), (200, 'ok', False, True))
        import subprocess
        r_ = subprocess.run([sys.executable, __file__, '--mapa', str(tmp / 'no-hay.json')], capture_output=True, text=True,
                            env=dict(__import__('os').environ, CRITERIO_ABIERTO='1', CRITERIO_ACCESO=''), timeout=20)
        ok('abierto a la red sin control de acceso, no arranca', (r_.returncode, 'CRITERIO_ACCESO' in r_.stderr), (2, True))
        cod, man = pedir('/manifest.webmanifest')
        ok('el celular instala Rostrum y abre en tu avance', (cod, json.loads(man).get('start_url')), (200, '/avance'))
        ok('toda página trae el manifiesto', '<link rel="manifest"' in portada_html, True)
        c_ = http.client.HTTPConnection('127.0.0.1', puerto, timeout=5); c_.request('GET', '/icono-180.png'); r_ = c_.getresponse()
        ok('el ícono de la app', (r_.status, r_.read()[:4]), (200, b'\x89PNG')); c_.close()

        # Las rutas amables redirigen al archivo: ver el comentario de ALIAS. Se comprueba
        # por contenido y no por igualdad, porque al servirse la página lleva el árbol.
        def llega(ruta, texto):
            cod, cuerpo = seguir(ruta)
            return cod == 200 and texto in cuerpo

        ok('la sección PMO redirige a su archivo', llega('/pmo', '<h1>pmo</h1>'), True)
        ok('el comité redirige a su archivo',
           llega('/decisiones', '<h1>decisiones</h1>'), True)
        ok('el listado de proyectos redirige',
           llega('/proyectos', '<h1>listado de proyectos</h1>'), True)
        ok('el listado de productos redirige',
           llega('/productos', '<h1>listado de productos</h1>'), True)
        ok('un proyecto redirige', llega('/p/PRY-001', '<h1>uno</h1>'), True)
        ok('un producto redirige',
           llega('/producto/cuenta-transaccional', '<h1>la cuenta</h1>'), True)
        ok('el archivo se sirve con su contenido intacto',
           '<h1>listado de proyectos</h1>' in pedir('/proyectos.html')[1], True)

        # Que el menú del servidor y el de las páginas no se separen nunca.
        ok('las secciones son las mismas que las de informe.py',
           sorted(ALIAS[r] for r in ('/pmo', '/proyectos', '/productos')),
           sorted(a for _, _, a in informe.SECCIONES))

        # Lo de arriba lo ve cualquiera. Esto no.
        ok('no se sale de la carpeta con ..', pedir('/p/../../secreto')[0], 404)
        ok('no se sale con una ruta absoluta', pedir('/p//etc/hostname')[0], 404)
        ok('no sirve un archivo que no es del informe', pedir('/p/secreto')[0], 404)
        ok('ni pidiéndolo por su nombre de archivo', pedir('/../secreto.txt')[0], 404)
        ok('un producto que no existe es 404', pedir('/producto/inventado')[0], 404)
        ok('una ruta inventada es 404', pedir('/administrar')[0], 404)
        ok('no acepta POST en otra ruta', pedir('/pmo', 'POST', 'x=1')[0], 404)

        est_json = json.loads(pedir('/estado.json')[1])
        ok('la frescura dice qué proyectos hay', est_json['proyectos'], ['PRY-001'])
        ok('la frescura dice qué productos hay', est_json['productos'],
           ['cuenta-transaccional'])
        ok('la frescura dice de cuándo es el informe',
           est_json['informe_generado'] is not None, True)

        antes = (est / 'records' / 'PRY-001.json').read_text(encoding='utf-8')
        cod, cuerpo = pedir('/peticion', 'POST',
                            urllib.parse.urlencode({'asunto': 'explicar',
                                                    'proyecto': 'PRY-001',
                                                    'de': 'Quien sea',
                                                    'texto': '¿De dónde sale el verde?'}))
        ok('la petición se acepta', cod, 200)
        ok('la petición se confirma en pantalla', 'Queda anotada' in cuerpo, True)
        ok('la petición quedó en la cola', len(pendientes(est)), 1)
        ok('la ficha NO cambió', (est / 'records' / 'PRY-001.json').read_text(encoding='utf-8'), antes)
        ok('la cola vive en su propia carpeta', buzon(est).name, 'peticiones')

        grande = urllib.parse.urlencode({'texto': 'x' * (TOPE_PETICION + 100)})
        ok('una petición enorme se rechaza', pedir('/peticion', 'POST', grande)[0], 413)
        ok('y no entró en la cola', len(pendientes(est)), 1)

        # ── /peticiones: la abierta, y la respondida con lo que el agente dejó
        ok('las peticiones se listan, con lo que se pidió',
           '¿De dónde sale el verde?' in pedir('/peticiones')[1] and 'Abiertas · 1' in pedir('/peticiones')[1], True)
        f_ = next(buzon(est).glob('*.json'))
        r_ = json.loads(f_.read_text(encoding='utf-8'))
        r_.update(respondida='2026-09-29', respuesta='Sale del acta del comité del 11, p. 2.')
        f_.write_text(json.dumps(r_, ensure_ascii=False), encoding='utf-8'); olvidar()
        ok('la respondida dice cuándo y qué se respondió',
           all(x in pedir('/peticiones')[1] for x in ('Respondidas · 1', 'Sale del acta del comité del 11', '2026-09-29')), True)
        # ── la decisión: queda junto a la señal que se arrastra, y no la apaga
        cod, cuerpo = pedir('/peticion', 'POST', urllib.parse.urlencode(
            {'asunto': 'decidir', 'proyecto': 'PRY-001', 'de': 'La patrocinadora',
             'texto': 'Acepto el retraso hasta el 30 de octubre'}))
        ok('la decisión se recibe y dice que no apaga la señal', (cod, 'no apaga ninguna señal' in cuerpo), (200, True))
        arr = pedir('/arrastres')[1]
        ok('lo que se arrastra muestra la decisión junto a la señal, con quién y cuándo',
           'Acepto el retraso hasta el 30 de octubre' in arr and 'La patrocinadora' in arr and 'aún no la acusa' in arr, True)
        ok('y el caso la lista', 'Las decisiones registradas en el portal' in pedir('/caso/PRY-001')[1], True)
        ok('la ficha sigue sin cambiar', (est / 'records' / 'PRY-001.json').read_text(encoding='utf-8'), antes)
        for f_ in buzon(est).glob('*.json'):
            r_ = json.loads(f_.read_text(encoding='utf-8'))
            if r_.get('asunto') == 'decidir':
                f_.unlink()
        olvidar()
        # ── qué cambió en todas las familias, desde la historia de corridas
        cam = pedir('/cambios?desde=2026-08-01&hasta=2026-09-30')[1]
        ok('qué cambió cuenta las nuevas y las resueltas',
           ('<span class="n">2</span><span class="q">señales nuevas</span>' in cam,
            '<span class="n">1</span><span class="q">resueltas</span>' in cam), (True, True))
        ok('una fecha mal escrita es 400', pedir('/cambios?desde=ayer')[0], 400)
        # ── buscar: en lo que el portal ya publica
        ok('buscar encuentra una página del informe', 'listado de proyectos' in pedir('/buscar?q=LISTADO')[1], True)
        ok('con menos de tres letras no busca', '<mark>' in pedir('/buscar?q=pr')[1], False)
        ok('lo buscado se escapa', 'value="&lt;script&gt;"' in pedir('/buscar?q=%3Cscript%3E')[1], True)


        # Que la tabla de rutas y el `if` digan lo mismo. Una ruta declarada y no
        # servida sale en el README como una promesa que devuelve 404.
        vivas = []
        for r in RUTAS:
            if r in ('/peticion', '/familia/<sigla>', '/reporte/<area>/<instancia>/<archivo>'):
                continue  # son de las familias CFO y CLO: las prueba el mapa, más abajo
            prueba = r
            if r.startswith('/p/'):
                prueba = '/p/PRY-001'
            elif r.startswith('/producto/'):
                prueba = '/producto/cuenta-transaccional'
            elif r.startswith('/historia/'):
                # La historia de un caso que el estado de prueba no tiene responde 404 con
                # razón. Lo que se comprueba aquí es que la ruta exista, no que haya datos.
                prueba = '/historia/PRY-001'
            elif r.startswith('/corrida/'):
                prueba = '/corrida/portafolio/-/2026-08-31-sweep-1'
            elif r.startswith('/agente/'):
                prueba = '/agente/portafolio'
            elif r.startswith('/caso/'):
                prueba = '/caso/PRY-001'
            cod = pedir(prueba)[0]
            if cod in (200, 302):
                vivas.append(r)
        ok('todas las rutas declaradas responden', sorted(vivas),
           sorted(set(RUTAS) - {'/peticion', '/familia/<sigla>', '/reporte/<area>/<instancia>/<archivo>'}))

        # ── la familia: los mismos robots que los README y el portal
        ok('la portada presenta la familia con sus tres agentes y una sola puerta, la de la familia',
           (pedir('/')[1].count('class="robot cr-anima"'), 'href="/familia/pmo"' in pedir('/')[1]), (3, True))
        ok('y la página de un agente lleva el suyo',
           'aria-label="alba"' in pedir('/agente/producto')[1], True)

        # ── la historia
        cod, cuerpo = pedir('/corridas')
        ok('la historia lista las corridas', cod == 200 and '2026-08-31' in cuerpo, True)
        ok('y dice de qué agente es cada una', 'portafolio' in cuerpo, True)
        ok('el filtro por agente deja solo las suyas',
           pedir('/corridas?agente=producto')[1].count('<tr>'), 0)
        ok('y el del portafolio sí las trae',
           pedir('/corridas?agente=portafolio')[1].count('<tr>') >= 2, True)
        # El árbol tiene que estar en TODAS las páginas servidas, no solo en las que el
        # servidor redacta. Si aparece en /corridas y desaparece en /pmo, el lector se
        # queda sin saber dónde está — y es lo primero que se nota.
        ok('el informe servido lleva el árbol',
           'class="arbol"' in pedir('/index.html')[1], True)
        ok('y marca la rama en la que está',
           'aria-current="page"' in pedir('/index.html')[1], True)
        ok('el archivo en disco sigue sin árbol, para abrirlo sin servidor',
           'class="arbol"' in (inf / 'index.html').read_text(encoding='utf-8'), False)
        ok('el árbol lleva a los tres agentes por el mismo portal',
           all(x in cuerpo for x in ('Samuel', 'Alba', '/agente/proyecto',
                                     '/agente/producto')), True)
        # El menú es corto y fijo; el catálogo de funciones vive en la página del agente.
        ok('el menú: inicio y lo que vence arriba, una entrada por familia, el rastro y preguntar',
           all(x in cuerpo for x in ('>Inicio<', '>Lo que vence', '>Las familias<', '>El rastro<', 'Preguntar a un agente'))
           and cuerpo.count('<p class="g">') == 2 and cuerpo.count('<details class="fam"') == 1, True)
        ok('y cuenta las corridas de cada agente',
           '/agente/portafolio' in cuerpo and '/agente/proyecto' in cuerpo and '/agente/producto' in cuerpo, True)
        ok('en pantallas chicas el menú se pliega tras un botón',
           'class="menu-boton"' in cuerpo and '.menu-caja:checked ~ .arbol' in cuerpo, True)
        cod, vera = pedir('/agente/portafolio')
        ok('el robot del agente hace su gesto, con la hoja de los gestos una sola vez y quieto si se pide',
           ('cr-anima' in vera and 'g-mira' in vera and vera.count('@keyframes cr-mira') == 1
            and 'prefers-reduced-motion' in vera), True)
        # Cuántos comandos tiene cada agente lo dice su carpeta de comandos, no esta prueba.
        _n = lambda pl: len(list((Path(__file__).resolve().parents[2] / pl / 'commands').glob('*.md')))
        ok(f'la página del agente lleva sus {_n("criterio-portfolio")} funciones, corran o no',
           cod == 200 and vera.count('<code class="cmd">/criterio-portfolio:') == _n('criterio-portfolio'), True)
        ok('cada una con nombre que se entiende y su grupo explicado',
           'Barrido: una ficha por proyecto' in vera
           and 'Instalar, saber qué toca hoy' in vera, True)
        ok('y las de Samuel y Alba también',
           pedir('/agente/proyecto')[1].count('<code class="cmd">/criterio-project:') == _n('criterio-project')
           and pedir('/agente/producto')[1].count('<code class="cmd">/criterio-product:') == _n('criterio-product'), True)
        ok('un agente que no existe responde 404', pedir('/agente/nadie')[0], 404)
        cod, arr = pedir('/arrastres')
        ok('lo que se arrastra tiene página propia, con la señal en palabras y su código debajo',
           cod == 200 and 'Desviación en tiempo<span class="cita"><code>variance_<wbr>time</code>' in arr
           and '/caso/PRY-001' in arr, True)
        solo = pedir('/corridas?agente=portafolio&que=portfolio-scan')[1]
        ok('el filtro por comando deja solo las suyas',
           '>Barrido: una ficha por proyecto<span class="cita">' in solo and 'Informe del portafolio<span' not in solo, True)
        cod, una = pedir('/corrida/portafolio/-/2026-08-31-sweep-1')
        ok('una corrida registrada solo por `corrida` tiene su página',
           cod == 200 and 'la primera' in una and 'Lo que produjo' in una, True)
        # El rastro del arnés: una invocación con su página, incrustando las cifras.
        ev = tmp / 'rastro'
        (ev / 'portafolio').mkdir(parents=True)
        (ev / 'portafolio' / 'corridas.json').write_text(json.dumps([
            {'id': '2026-09-08-status-report-1', 'agente': 'portafolio',
             'comando': 'status-report', 'args': 'PRY-001', 'caso': 'PRY-001',
             'fecha': '2026-09-08', 'inicio': '2026-09-08T10:00:00',
             'fin': '2026-09-08T10:01:30', 'segundos': 90, 'respuestas': 1,
             'subagentes': 3, 'concurrentes': 3, 'workers': 1, 'exceso': True,
             'salida': True,
             'medidas': [{'que': 'status-report', 'id': '2026-09-08-status-report-1',
                          'hallazgos': 1, 'por_senal': {'variance_time': 1}}]}]),
            encoding='utf-8')
        (ev / 'portafolio' / '2026-09-08-status-report-1.html').write_text(
            portafolio.pagina_corrida('Corrida · 2026-09-08-status-report-1',
                                      '# Corrida\n\n## Lo que el agente mostró\n\n'
                                      'semáforo rojo sin explicar\n', '2026-09-08'),
            encoding='utf-8')
        Manejador.evidencia = ev
        ok('la página de una corrida no se ensancha en un teléfono: su bloque se desplaza',
           '.bloque{overflow-x:auto' in portafolio.pagina_corrida('c', '# c', '2026-09-08'), True)
        con_rastro = pedir('/corridas')[1]
        ok('la corrida del arnés está en la tabla con caso y duración',
           '2026-09-08 10:00' in con_rastro and '>90<' in con_rastro, True)
        ok('y el paralelismo que excede lo configurado va en rojo',
           'class="n exceso"' in con_rastro and '3 · 3 a la vez' in con_rastro, True)
        cod, caso = pedir('/caso/PRY-001')
        ok('la página del caso junta lo que los agentes hicieron sobre él',
           cod == 200 and '/corrida/portafolio/2026-09-08-status-report-1' in caso
           and 'Estado de un proyecto' in caso and 'Lo que sigue abierto' in caso, True)
        ok('y la tabla de corridas enlaza al caso y al agente',
           '<a href="/caso/PRY-001">PRY-001</a>' in con_rastro
           and '<a href="/agente/portafolio">Vera</a>' in con_rastro, True)
        cod, una = pedir('/corrida/portafolio/2026-09-08-status-report-1')
        ok('su página abre con el árbol encima',
           cod == 200 and 'semáforo rojo' in una and 'class="arbol"' in una, True)
        ok('y el filtro por caso deja solo las suyas',
           pedir('/corridas?caso=PRY-001')[1].count('>Estado de un proyecto<span class="cita">'), 1)
        ok('una corrida que no existe responde 404',
           pedir('/corrida/portafolio/2026-01-01-sweep-1')[0], 404)
        ok('ningún hueco del árbol queda sin rellenar',
           '<!--ARBOL' in con_rastro or '<!--ARBOL' in pedir('/index.html')[1], False)
        cuerpo = con_rastro
        ok('con el aviso de que es la historia de lo leído',
           'lo que el agente procesó' in pedir('/corridas')[1], True)
        cod, cuerpo = pedir('/historia/PRY-001')
        ok('la línea de tiempo separa lo abierto de lo resuelto',
           cod == 200 and 'Lo que sigue abierto' in cuerpo
           and 'Lo que se resolvió' in cuerpo, True)
        ok('un caso con nombre abre su página y uno con «..» no',
           (bool(CASO.match('tarjeta débito')), bool(CASO.match('../x')), bool(CASO.match('a/b'))),
           (True, False, False))
        ok('un caso con espacio en el nombre lleva la ruta codificada',
           (seg('tarjeta débito'), pedir('/historia/' + seg('PRY-001'))[0]), ('tarjeta%20d%C3%A9bito', 200))
        ok('la historia nombra la señal en palabras, y su clave solo debajo',
           'Desviación en tiempo<span class="cita">' in cuerpo and '<td>variance_time' not in cuerpo, True)
        cod, cuerpo = pedir('/corte?a=2026-08-31&b=2026-09-07')
        ok('el corte muestra el campo que cambió, con su nombre',
           cod == 200 and 'Cuándo cierra' in cuerpo and 'plan.end_date' not in cuerpo
           and '2026-06-30' in cuerpo, True)
        cod, cuerpo = pedir('/corte?a=1999-01-01&b=2026-09-07')
        ok('un corte que no existe lo dice en vez de reventar',
           cod == 404 and 'No hay instantánea del 1999-01-01' in cuerpo, True)
        primero = est / 'snapshots' / '2026-08-31.json'
        primero.rename(primero.with_suffix('.aparte'))
        cod, cuerpo = pedir('/corte')
        primero.with_suffix('.aparte').rename(primero)
        ok('con un solo corte el menú no lleva a un error',
           cod == 200 and 'Hay un solo corte' in cuerpo, True)

        # ── el mapa: las tres familias en un solo portal (ADR 0010)
        raiz = tmp / 'trabajo'

        def escribe(rel, cuerpo):
            f = raiz / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(cuerpo if isinstance(cuerpo, str) else json.dumps(cuerpo), encoding='utf-8')
        escribe('.criterio/portafolio/config.json', {'organization': {'name': 'Banco del Mapa'}, 'cycle': {'committee_next': '2026-10-15'},
                                                     'paths': {'state': 'pmo/estado', 'reports': 'pmo/informe'}})
        escribe('pmo/informe/index.html', informe.pagina('pmo', '<h1>pmo</h1>', '2026-10-06'))
        (raiz / 'pmo' / 'estado').mkdir(parents=True)
        escribe('.criterio/finanzas/900-banco/config.json', {'entity': {'name': 'Banco del Mapa'},
                                                             'paths': {'state': 'estado-finanzas/900-banco', 'documents': 'finanzas/900-banco'}})
        (raiz / 'finanzas' / '900-banco').mkdir(parents=True)
        mapa.raiz_mod.marcar(raiz / 'finanzas' / '900-banco', 'criterio-finance', '900-banco', 'Ana Prueba', dt.date(2026, 10, 1))
        escribe('estado-finanzas/900-banco/cierre/2026-09/resultados.json', {
            'agente': 'clara', 'periodo': '2026-09', 'alertas': [{'signal': 'project_budget_mismatch', 'key': 'pry:PRY-310'}],
            'vence': [{'fecha': '2026-10-08', 'que': 'T-04 · Conciliaciones firmadas', 'caso': '2026-09', 'estado': 'en plazo', 'comando': 'close-status'}]})
        escribe('estado-finanzas/900-banco/cierre/2026-09/reporte-close-status.md', '# close-status · Banco del Mapa\n\n## Lo que hay que atender\n\nLa tarea T-04 sin soporte.\n')
        escribe('estado-finanzas/900-banco/corridas.json', [{'id': '2026-10-06-close-status-1', 'que': 'close-status', 'fecha': '2026-10-06',
                                                            'hallazgos': 1, 'por_senal': {'project_budget_mismatch': 1},
                                                            'por_caso': {'PRY-310': ['project_budget_mismatch']}, 'salida': True},
                                                           {'id': '2026-10-06-variance-report-1', 'que': 'variance-report', 'fecha': '2026-10-06',
                                                            'hallazgos': 0, 'por_senal': {}, 'por_caso': {}, 'salida': True}])
        # Tomás comparte el estado con Clara: cada uno con lo suyo.
        escribe('.criterio/presupuesto/900-banco/config.json', {'entity': {'name': 'Banco del Mapa'}, 'paths': {'state': 'estado-finanzas/900-banco'}})
        escribe('estado-finanzas/900-banco/presupuesto/2026/resultados.json', {'agente': 'tomas', 'anio': '2026', 'alertas': [], 'vence': []})
        escribe('estado-finanzas/900-banco/presupuesto/2026/reporte-variance-report.md', '# variance-report\n\nLa ejecución del año.\n')
        escribe('estado-finanzas/900-banco/corridas/2026-10-06-close-status-1.md', '# Corrida del 2026-10-06 · close-status\n\n## Lo que produjo\n\nel cierre\n')
        escribe('.criterio/legal/900-banco/config.json', {'entity': {'name': 'Banco del Mapa'},
                                                          'paths': {'state': 'estado-legal/900-banco', 'documents': 'legal/900-banco'}})
        (raiz / 'legal' / '900-banco').mkdir(parents=True)
        escribe('estado-legal/900-banco/contratos/resultados.json', {
            'agente': 'fidel', 'alertas': [], 'vence': [{'fecha': '2026-11-01', 'que': 'límite del preaviso', 'caso': 'CTR-104',
                                                         'estado': 'pendiente', 'comando': 'obligations-calendar'}]})
        escribe('estado-legal/900-banco/contratos/reporte-obligations-calendar.md', '# obligations-calendar\n\nCTR-104: el preaviso vence el 2026-11-01.\n')
        escribe('estado-legal/900-banco/contratos/secreto.md', 'no es un reporte')
        # El rastro del arnés de la PMO, al lado: no puede tapar las corridas de las otras familias.
        escribe('.criterio/corridas/portafolio/corridas.json', [{'id': '2026-10-06-portfolio-scan-1', 'comando': 'portfolio-scan',
                                                                 'fecha': '2026-10-06', 'inicio': '2026-10-06T09:00', 'salida': True}])
        mapa.guardar(raiz)
        cfg_m, entradas_m, _ = mapa.cargar(mapa.destino(raiz))
        Manejador.entradas, Manejador.evidencia = entradas_m, raiz / '.criterio' / 'corridas'
        cod, port = pedir('/')
        todas_ = indice(Manejador.evidencia, Manejador.entradas)
        ok('con el rastro del arnés de la PMO, las corridas de la CFO siguen en la historia',
           (sorted({c['agente'] for c in todas_}), '2026-10-06-close-status-1' in pedir('/corridas?agente=finanzas')[1]),
           (['finanzas', 'portafolio', 'presupuesto'], True))
        ok('con el mapa, la portada presenta las tres familias con todos sus agentes',
           (cod, port.count('class="robot cr-anima"'), port.count('class="fam-card"')), (200, 8, 3))
        ok('el menú lleva una entrada por familia, plegada, y abre la de la página que se mira',
           (port.count('<details class="fam"'), port.count('<details class="fam" open'),
            pedir('/agente/finanzas')[1].count('<details class="fam" open><summary><span class="sig">CFO')), (3, 0, 1))
        ok('lo que vence lleva su número en el menú solo si algo ya pasó su fecha',
           ('class="n alerta"' in port) == (atencion(Manejador.entradas, dt.date.today().isoformat())['pasadas'] > 0), True)
        cod, tomas = pedir('/agente/presupuesto')
        cod2, clara = pedir('/agente/finanzas')
        ok('dos agentes que comparten el estado: cada uno con sus reportes y sus corridas, no los del otro',
           ('reporte-variance-report' in tomas, 'reporte-close-status' in tomas, 'reporte-close-status' in clara,
            'reporte-variance-report' in clara), (True, False, True, False))
        h_m = historia(entradas_m)
        ok('y la historia no duplica la corrida que está en el estado compartido',
           sorted((c['agente'], c['que']) for c in h_m['corridas'] if c['agente'] in ('finanzas', 'presupuesto')),
           [('finanzas', 'close-status'), ('presupuesto', 'variance-report')])
        ok('y una puerta por familia, más lo que vence',
           all(x in port for x in ('/familia/cfo', '/familia/clo', '/vence', '/pmo')), True)
        ok('el formulario deja elegir a quién va la pregunta',
           'value="finanzas/900-banco"' in port and 'Fidel · Banco del Mapa' in port, True)
        cod, fam = pedir('/familia/cfo')
        ok('la página de la familia CFO lleva el reporte de Clara y sus señales abiertas',
           cod == 200 and '/reporte/finanzas/900-banco/cierre/2026-09/reporte-close-status.md' in fam and 'Estado del cierre' in fam, True)
        ok('la familia se ve entera: Tomás está en la portada aunque no haya corrido', '/agente/presupuesto' in port, True)
        # La marca de docs/design.md: el símbolo, «Criterio» y la promesa; cada familia con su sigla y su función.
        ok('la cabecera lleva el símbolo, «Criterio» y la promesa; la pestaña, el símbolo',
           ('class="simbolo"' in port, f'<span class="m2">{PROMESA}</span>' in port, f'href="{ICONO}"' in port,
            '<link rel="icon" href="data:,">' in port), (True, True, True, False))
        ok('la familia se presenta con su logotipo y la función en palabras, en la página, la tarjeta y las migas',
           ('<h1 class="fam-h1"><span class="logo">' in fam and '<p class="fn-h1">El área financiera</p>' in fam,
            '<title>Criterio CFO · El área financiera · Rostrum</title>' in fam,
            port.count('<span class="sg">'), '<a href="/familia/cfo">Criterio CFO</a>' in clara), (True, True, 3, True))
        # Dónde trabaja cada agente, con la ruta completa en este equipo (el mapa la guarda relativa).
        sin_wbr = fam.replace('<wbr>', '')
        ok('la familia dice dónde trabaja cada agente: la raíz, los documentos, el estado y la configuración, completos',
           ('id="donde"' in fam, str(raiz.resolve()) in sin_wbr,
            str((raiz / 'finanzas' / '900-banco').resolve()) in sin_wbr,
            str((raiz / '.criterio' / 'finanzas' / '900-banco' / 'config.json').resolve()) in sin_wbr,
            '/familia/cfo#donde' in port), (True, True, True, True, True))
        ok('con la marca de la carpeta o el aviso de que falta',
           ('Marcada con <code>_CRITERIO_FINANZAS.txt</code> el 2026-10-01 por Ana Prueba' in fam,
            'deja <code>_CRITERIO_LEGAL.txt</code>' in pedir('/familia/clo')[1]), (True, True))
        ok('y la página del agente y la de la PMO también',
           ('id="donde"' in clara and str((raiz / 'finanzas' / '900-banco').resolve()) in clara.replace('<wbr>', ''),
            'id="donde"' in pedir('/familia/pmo')[1]), (True, True))
        ok('la portada dice qué carpeta sirve', str(raiz.resolve()) in port.replace('<wbr>', ''), True)
        cod_r, res_ = pedir('/resumen/cfo')
        ok('el resumen ejecutivo de una familia: una página que se imprime, con sus cifras y su fecha',
           (cod_r, 'Resumen ejecutivo al' in res_, '@page' in res_, 'señales abiertas' in res_,
            '/resumen/cfo' in fam, pedir('/resumen/nadie')[0]), (200, True, True, True, True, 404))
        cod_en, dir_en = pedir('/direccion?l=en')
        ok('la dirección también en inglés, para la junta, y con un enlace de vuelta al español',
           (cod_en, 'The executive view' in dir_en, 'lang="en"' in dir_en, 'Español' in dir_en), (200, True, True, True))
        # Rostrum entero en inglés: `?l=en` en cualquier página, y la galleta lo sostiene en las siguientes.
        _, ini_en = pedir('/?l=en')
        _, ini_es = pedir('/')
        _, fam_en = pedir('/familia/cfo', galleta='rostrum_l=en')
        ok('Rostrum en inglés: el menú, el pie y el salto al contenido; el español sigue igual, con el enlace al inglés',
           ('lang="en"' in ini_en, 'Ask an agent' in ini_en, 'Skip to content' in ini_en, 'Served by' in ini_en,
            'Preguntar a un agente' in ini_en, 'hreflang="es"' in ini_en,
            'lang="es"' in ini_es, 'Preguntar a un agente' in ini_es, 'hreflang="en"' in ini_es,
            'lang="en"' in fam_en, 'The finance area' in fam_en),
           (True, True, True, True, False, True, True, True, True, True, True))
        _, con_ = pedir('/consumo')
        ok('el consumo muestra la eficiencia: cada palanca con su antes, su después y la ronda que la midió',
           ('<h2>La eficiencia</h2>' in con_, 'Las palancas' in con_, 'Medido en' in con_), (True, True, True))
        # Lo que escribió un agente no se traduce: el reporte, entre sus marcas, es el mismo en los dos idiomas.
        enl = re.search(r'href="(/reporte/[^"]+)"', fam)
        if enl:
            r_es = pedir(html.unescape(enl.group(1)))[1]
            r_en = pedir(html.unescape(enl.group(1)), galleta='rostrum_l=en')[1]
            trozo = lambda h_: [re.sub(r'<span lang="es">(.*?)</span>', r'\1', x, flags=re.S)
                                for x in re.findall(r'<!--agente-->(.*?)<!--/agente-->', h_, re.S)]
            ok('el reporte de un agente va en inglés solo en lo de Rostrum: lo que escribió el motor no cambia, '
               'y lleva su idioma para el lector de pantalla',
               (bool(trozo(r_es)), trozo(r_es) == trozo(r_en), 'lang="en"' in r_en, '<span lang="es">' in r_en),
               (True, True, True, True))
        cod_ent, ent_ = pedir('/entidades')
        ok('las entidades y los países del mapa, cada una con su vista de la dirección',
           (cod_ent, 'Entidades y países' in ent_, '/direccion?entidad=' in ent_, pedir('/direccion?entidad=nadie')[0]), (200, True, True, 404))
        cod_cr, cr_ = pedir('/cruces')
        ok('lo que cruza: los casos que miran dos o más familias, o el aviso de que todavía no hay',
           (cod_cr, 'Lo que cruza' in cr_, '/caso/' in cr_ or 'Todavía ningún caso' in cr_), (200, True, True))
        cod_d, dir_ = pedir('/direccion')
        ok('la dirección: cada área del mapa en una fila, con su resumen, y lo primero que vence en cada una',
           (cod_d, 'La dirección' in dir_, '/resumen/cfo' in dir_, '/resumen/clo' in dir_, '@page' in dir_,
            'href="/direccion"' in pedir('/')[1]), (200, True, True, True, True, True))
        cod_pmo, pmo_ = pedir('/familia/pmo')
        ok('una familia que no existe es 404; la PMO tiene su página de familia con sus cuatro vistas',
           (pedir('/familia/cxo')[0], cod_pmo, all(r in pmo_ for r in ('href="/pmo"', 'href="/decisiones"',
            'href="/proyectos"', 'href="/productos"'))), (404, 200, True))
        cod, rep_ = pedir('/reporte/finanzas/900-banco/cierre/2026-09/reporte-close-status.md')
        ok('el reporte se sirve tal como lo escribió el motor', cod == 200 and 'La tarea T-04 sin soporte' in rep_, True)
        ok('y solo los reportes: ni otro archivo del estado ni una ruta que salga de él',
           (pedir('/reporte/legal/900-banco/contratos/secreto.md')[0],
            pedir('/reporte/legal/900-banco/contratos/resultados.json')[0],
            pedir('/reporte/legal/900-banco/../../pmo/informe/index.html')[0],
            pedir('/reporte/legal/otra/contratos/reporte-obligations-calendar.md')[0]), (404, 404, 404, 404))
        cod, ven = pedir('/vence')
        ok('lo que vence junta las listas de cada motor y el comité, ordenadas por fecha',
           cod == 200 and ven.index('2026-10-08') < ven.index('2026-10-15') < ven.index('2026-11-01')
           and 'Próximo comité' in ven and '/caso/CTR-104' in ven, True)
        cod, ctr = pedir('/caso/CTR-104')
        ok('cada caso que nombra lo que vence tiene su página, con lo que vence sobre él (auditoría 2026-11-13: 404)',
           cod == 200 and 'límite del preaviso' in ctr, True)
        Manejador.raiz, Manejador.medir_consumo = raiz, False
        cod, cons = pedir('/consumo')
        ok('el consumo sin un sí no mide, lo dice, y muestra lo que cuesta cada comando en las pruebas',
           cod == 200 and 'No se está midiendo' in cons and 'Una pasada' in cons and '/agente/finanzas' in cons, True)
        import os
        sesiones = raiz.parent / 'sesiones-claude'
        (sesiones / 'projects' / consumo.codificar(raiz.resolve())).mkdir(parents=True)
        (sesiones / 'projects' / consumo.codificar(raiz.resolve()) / 's.jsonl').write_text('\n'.join(json.dumps(x) for x in (
            {'type': 'user', 'sessionId': 's', 'cwd': str(raiz.resolve()), 'timestamp': '2026-11-10T10:00:00Z',
             'message': {'content': '<command-name>/criterio-finance:close-scan</command-name>'}},
            {'type': 'assistant', 'sessionId': 's', 'cwd': str(raiz.resolve()), 'timestamp': '2026-11-10T10:00:01Z',
             'message': {'id': 'm', 'usage': {'input_tokens': 1000, 'output_tokens': 2500, 'cache_read_input_tokens': 700000}}})),
            encoding='utf-8')
        antes = os.environ.get('CLAUDE_CONFIG_DIR')
        os.environ['CLAUDE_CONFIG_DIR'] = str(sesiones)
        Manejador.medir_consumo = True
        cod, cons = pedir('/consumo')
        ok('con el sí, el consumo de la organización por familia y por agente, con su referencia de las pruebas',
           cod == 200 and '704 mil' in cons and 'Por agente y comando' in cons and 'CFO · ' in cons, True)
        if antes is None:
            os.environ.pop('CLAUDE_CONFIG_DIR')
        else:
            os.environ['CLAUDE_CONFIG_DIR'] = antes
        Manejador.raiz, Manejador.medir_consumo = None, False
        # ── los documentos de cada agente: cuántos, de cuándo, y los que llegaron después de su corrida
        docs_ = raiz / 'finanzas' / '900-banco'
        (docs_ / '10-mayor').mkdir(parents=True, exist_ok=True)
        (docs_ / '10-mayor' / 'mayor-2026-08.xlsx').write_bytes(b'x')
        (docs_ / '10-mayor' / 'mayor-2026-10.xlsx').write_bytes(b'x')
        (docs_ / '10-mayor' / '.~lock.mayor.xlsx#').write_bytes(b'x')
        os.utime(docs_ / '10-mayor' / 'mayor-2026-08.xlsx', (1767225600, 1767225600))   # 2026-01-01
        futuro = time.time() + 86400
        os.utime(docs_ / '10-mayor' / 'mayor-2026-10.xlsx', (futuro, futuro))
        olvidar()
        cod, ins = pedir('/insumos')
        ok('los documentos: la carpeta, cuántos archivos y cuántos llegaron después de la corrida, sin nombres',
           (cod, '<code>10-mayor</code>' in ins, 'mayor-2026-10' in ins, '1 archivo nuevo' in ins), (200, True, False, True))
        ok('la familia dice de cuándo son los documentos de su agente', 'después de su última corrida' in pedir('/familia/cfo')[1], True)
        ok('y la portada cuenta al agente con documentos sin procesar', 'documentos que llegaron después' in pedir('/')[1], True)
        ok('buscar encuentra el reporte de un agente', 'La tarea T-04 sin soporte' in pedir('/buscar?q=t-04')[1].replace('<mark>', '').replace('</mark>', ''), True)
        cod, hist = pedir('/corridas')
        ok('la historia trae las corridas de Clara con las de la PMO',
           cod == 200 and '<a href="/agente/finanzas">Clara</a>' in hist, True)
        ok('y el menú tiene las familias', '>Las familias<' in hist and '/familia/clo' in hist, True)
        cod, caso_ = pedir('/caso/PRY-310')
        ok('el caso cruza familias: la señal de Clara sobre un proyecto de la PMO, con quién la levantó',
           cod == 200 and 'project_<wbr>budget_<wbr>mismatch' in caso_ and '<a href="/agente/finanzas">Clara</a>' in caso_, True)
        # La estructura que un lector de pantalla necesita, en cada página que sirve el portal: se
        # recorren los enlaces desde la portada y cada página tiene que cumplirla.
        vistas_, cola_, malas = set(), ['/'], []
        while cola_ and len(vistas_) < 120:
            r_ = cola_.pop(0)
            if r_ in vistas_:
                continue
            vistas_.add(r_)
            res_ = pedir(r_)
            if len(res_) == 3:
                cola_.append(res_[2]); continue
            cod_, html_ = res_
            if cod_ != 200 or '<html' not in html_:
                continue
            if not (html_.count('<h1') == 1 and '<main id="contenido"' in html_ and 'href="#contenido"' in html_
                    and '<title>' in html_ and 'lang="es"' in html_):
                malas.append(r_)
            for h_ in re.findall(r'href="(/[^"#]*)"', html_):
                h_ = html.unescape(h_)
                if h_ not in vistas_ and not h_.endswith('.json'):
                    cola_.append(h_)
        ok(f'las {len(vistas_)} páginas enlazadas tienen un h1, el salto al contenido, main, título e idioma',
           (len(vistas_) > 30, malas), (True, []))
        cod, fidel = pedir('/agente/legal')
        ok(f'la página de Fidel lleva sus {_n("criterio-legal")} comandos y sus reportes',
           cod == 200 and fidel.count('<code class="cmd">/criterio-legal:') == _n('criterio-legal') and 'Sus reportes' in fidel, True)
        cod, _r = pedir('/peticion', 'POST', urllib.parse.urlencode({'para': 'legal/900-banco', 'texto': '¿Quién decide CTR-104?'}))
        ok('la petición llega al estado del agente que se eligió, y a ningún otro',
           (cod, len(pendientes(raiz / 'estado-legal' / '900-banco')), len(pendientes(raiz / 'pmo' / 'estado'))), (200, 1, 0))
        pedir('/peticion', 'POST', urllib.parse.urlencode({'para': 'finanzas/900-banco', 'texto': '¿Y la T-04?'}))
        ok('en un estado compartido, la petición es de quien se eligió: Clara la ve y Tomás no',
           (len(pendientes(raiz / 'estado-finanzas' / '900-banco', 'clara')), len(pendientes(raiz / 'estado-finanzas' / '900-banco', 'tomas'))),
           (1, 0))
        ok('a un agente que no está en el mapa no se escribe',
           pedir('/peticion', 'POST', urllib.parse.urlencode({'para': 'cumplimiento/900-banco', 'texto': 'x'}))[0], 404)
        ok('la frescura dice de cuándo es lo de cada agente y cuántas peticiones tiene',
           sorted((a['id'], a['peticiones']) for a in json.loads(pedir('/estado.json')[1])['agentes']),
           [('finanzas/900-banco', 1), ('legal/900-banco', 1), ('portafolio', 0), ('presupuesto/900-banco', 0)])
        Manejador.entradas = entradas_legado(inf, est)

        # Lo privado no sale (ADR 0019): el reporte, las señales y la corrida de las comisiones.
        ing = raiz / 'estado-comercial' / '900-banco'
        (ing / 'ingresos' / '2026-10').mkdir(parents=True, exist_ok=True)
        (ing / 'ingresos' / '2026-10' / 'resultados.json').write_text(json.dumps(
            {'agente': 'valeria', 'alertas': [{'signal': 'commission_differs_from_plan', 'detail': 'Ana', 'key': 'comision:2026-10:ana'},
                                              {'signal': 'won_without_contract', 'detail': 'OPP-101', 'key': 'contrato:OPP-101'}],
             'partes': {'commission-check': {'comisiones': [1]}, 'won-to-invoice': {}}}), encoding='utf-8')
        for c in ('commission-check', 'won-to-invoice'):
            (ing / 'ingresos' / '2026-10' / f'reporte-{c}.md').write_text(f'# {c}\n', encoding='utf-8')
        xv = {'area': 'ingresos', 'instancia': '900-banco', 'nombre': 'Banco', '_estado': ing,
              'privados': {'commission-check': ['commission_differs_from_plan']}}
        r_v = resultados_de(xv)[0]['datos']
        ok('las comisiones no se publican: ni su reporte, ni su señal, ni su resultado',
           ([r['comando'] for r in reportes_de(xv)], [a['signal'] for a in r_v['alertas']], sorted(r_v['partes'])),
           (['won-to-invoice'], ['won_without_contract'], ['won-to-invoice']))
        ok('y su página tampoco', vista_reporte([xv], 'ingresos', '900-banco', 'ingresos/2026-10/reporte-commission-check.md', '2026-10-20')[0], 404)
        ok('se sabe que hubo señales privadas, no cuáles', resultados_de(xv)[0]['privadas'], True)
        # Guillermo: todas sus señales son privadas por omisión (ADR 0023). La página no dice «sin
        # señales abiertas»: dice que las hay fuera del portal y qué configuración las abre.
        vul = raiz / 'estado-seguridad' / '900-banco'
        (vul / 'vulnerabilidades' / '2026-10').mkdir(parents=True, exist_ok=True)
        (vul / 'vulnerabilidades' / '2026-10' / 'resultados.json').write_text(json.dumps(
            {'agente': 'guillermo', 'periodo': '2026-10', 'alertas': [{'signal': 'vuln_past_sla', 'detail': 'srv-01 · CVE-2099-1', 'key': 'sla:1'}],
             'partes': {'vuln-sla': {}}}), encoding='utf-8')
        xg = {'area': 'vulnerabilidades', 'instancia': '900-banco', 'nombre': 'Banco', '_estado': vul,
              'privados': {'vuln-sla': ['vuln_past_sla', 'vuln_exception_expired']}}
        pg = vista_familia([xg], 'ciso', '2026-10-20')[1]
        ok('la página de la CISO no dice «sin señales» de lo que deja fuera, ni muestra la vulnerabilidad',
           ('Sin señales abiertas' in pg, 'no se publican en este portal' in pg, 'vulnerability.publish' in pg, 'CVE-2099-1' in pg),
           (False, True, True, False))
        ok('y su tarjeta en la portada tampoco', 'Sus señales no se publican aquí' in tarjeta_familia('ciso', [xg], atencion([xg], '2026-10-20'), {}), True)
        ok('el escape impide inyectar en la confirmación',
           '<script>x</script>' not in pedir('/peticion', 'POST',
                                   urllib.parse.urlencode({'de': '<script>x</script>'}))[1], True)
    finally:
        srv.shutdown(); srv.server_close()

    print()
    if fallas:
        print(f'{len(fallas)} falla(s)')
        return 1
    print('todo pasa')
    return 0


ACCESOS = {'azure-easy-auth', 'aws-alb-oidc', 'google-iap', 'proxy-propio'}


def main() -> int:
    ap = argparse.ArgumentParser(description='Rostrum — el servidor de Criterio, uno para todas las familias.')
    # En un contenedor todo llega por variables de entorno (ver despliegue/): los argumentos ganan si vienen.
    env = os.environ.get
    ap.add_argument('--mapa', type=Path, default=Path(env('CRITERIO_MAPA')) if env('CRITERIO_MAPA') else None,
                    help='el mapa que deja server-setup: <carpeta>/.criterio/rostrum/config.json')
    ap.add_argument('--informe', type=Path, help='sin mapa: la carpeta que produjo informe.py')
    ap.add_argument('--estado', type=Path, help='sin mapa: la carpeta de estado de la PMO')
    ap.add_argument('--config', type=Path, default=None,
                    help='sin mapa: la configuración de la PMO, para saber de quién es')
    ap.add_argument('--evidencia', type=Path, default=None,
                    help='carpeta del rastro del arnés; por defecto <carpeta>/.criterio/corridas')
    ap.add_argument('--puerto', type=int, default=int(env('CRITERIO_PUERTO') or 8787))
    ap.add_argument('--host', default=env('CRITERIO_HOST') or None,
                    help='por defecto 127.0.0.1; con --abierto, 0.0.0.0')
    ap.add_argument('--abierto', action='store_true',
                    help='escuchar fuera de este equipo. SIN AUTENTICACIÓN: solo '
                         'detrás del control de acceso de tu organización')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    # Abierto a la red solo si quien lo despliega dice qué control de acceso tiene delante (decisión de 0005: hasta
    # que Rostrum tenga su propio inicio de sesión, lo pone la plataforma: Easy Auth, ALB con OIDC, IAP o su proxy).
    acceso = (env('CRITERIO_ACCESO') or '').strip().lower()
    if env('CRITERIO_ABIERTO') == '1':
        if acceso not in ACCESOS:
            print('Rostrum no se abre a la red sin control de acceso. Define CRITERIO_ACCESO con el que tiene delante: '
                  + ', '.join(sorted(ACCESOS)) + '. Ver despliegue/README.es.md.', file=sys.stderr)
            return 2
        args.abierto = True
    raiz, medir_consumo = None, False
    if env('CRITERIO_DEMO') == '1':
        # La demostración que trae el plugin, para probar la imagen antes de montar los datos de la organización.
        import tempfile
        import zipfile
        destino = Path(tempfile.mkdtemp(prefix='rostrum-demo-'))
        zipfile.ZipFile(Path(__file__).resolve().parent.parent / 'demo' / 'criterio-demo.zip').extractall(destino)
        args.mapa = destino / 'criterio-demo' / '.criterio' / 'rostrum' / 'config.json'
    if args.mapa:
        cfg, entradas, raiz = mapa.cargar(args.mapa)
        org = (cfg.get('organization') or {}).get('name') or ''
        evidencia = args.evidencia or raiz / '.criterio' / 'corridas'
        medir_consumo = bool((cfg.get('consumo') or {}).get('sesiones'))
        lengua = cfg.get('language') or ((cfg.get('report') or {}).get('language')) or lengua_de_agentes(entradas)
    else:
        if not args.informe or not args.estado:
            ap.error('--mapa, o --informe y --estado para servir solo la PMO (o usa --selftest)')
        if not args.estado.exists():
            ap.error(f'no existe la carpeta de estado: {args.estado}')
        entradas = entradas_legado(args.informe, args.estado)
        if args.config:
            entradas[0]['_config'] = args.config
        org = informe.nombre_organizacion(args.config)
        evidencia = args.evidencia
        lengua = None

    host = args.host or ('0.0.0.0' if args.abierto else '127.0.0.1')
    try:
        lengua = (os.environ.get('CRITERIO_IDIOMA') or lengua or 'es')[:2].lower()
        return arrancar(entradas, host, args.puerto, org, evidencia, raiz, medir_consumo, lengua)
    except OSError as err:
        print(f'No se pudo levantar en {host}:{args.puerto} — {err}', file=sys.stderr)
        if getattr(err, 'errno', None) in (48, 98, 10048):
            print('Ese puerto ya está ocupado. Prueba con --puerto 8788.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
