# Los videos y los GIF de las familias

```
cd docs/video
npm ci
npx playwright install chromium
PORTAL=<carpeta del portal> npm run grabar
```

La impresora tiene un solo dueño por parte. **La mecánica** es el componente del portal,
`components/criterio/CriterioFamily.tsx`: la hoja que se imprime y el robot que se enciende
cuando la hoja habla de él. **El texto de la hoja** de cada familia está en su
`families/criterio-<familia>/familia.json` (`impresora`), y **los robots, con sus gestos**, en
`plugins/criterio-server/scripts/robots.py`. El portal publica los dos en
`lib/criterioImpresora.ts` con `scripts/criterio-familias.mjs`. [`grabar.mjs`](grabar.mjs) trae
el componente y esa hoja, los monta en una página propia y graba (el video de YouTube, más abajo):

| Pieza | Formato | Para qué |
|---|---|---|
| [`criterio-pmo-familia-es.mp4`](criterio-pmo-familia-es.mp4) · [`criterio-pmo-familia-en.mp4`](criterio-pmo-familia-en.mp4) | Vertical 4:5, 1080×1350, H.264, con la tarjeta final de cifras | El post de LinkedIn |
| [`criterio-cfo-familia-es.mp4`](criterio-cfo-familia-es.mp4) · [`criterio-cfo-familia-en.mp4`](criterio-cfo-familia-en.mp4) | Igual, la CFO, con su tarjeta final | El post de LinkedIn de la CFO |
| [`../img/es/robots.gif`](../img/es/robots.gif) · [`../img/en/robots.gif`](../img/en/robots.gif) | Apaisado, 1120 px, la impresión completa de la PMO | El README de la familia PMO |
| [`../img/es/robots-cfo.gif`](../img/es/robots-cfo.gif) · [`../img/en/robots-cfo.gif`](../img/en/robots-cfo.gif) | Igual, la CFO | El diseño de la familia CFO |
| [`../img/es/robots-clo.gif`](../img/es/robots-clo.gif) · [`../img/en/robots-clo.gif`](../img/en/robots-clo.gif) | Igual, la CLO | El diseño de la familia CLO |
| [`../img/es/robots-ea.gif`](../img/es/robots-ea.gif) · [`../img/en/robots-ea.gif`](../img/en/robots-ea.gif) | Igual, la EA | La página de la familia EA |
| `youtube/criterio-<familia>-youtube-{es,en}.mp4` | Horizontal 16:9, 1920×1080, H.264, unos noventa segundos | El canal de YouTube; no se versiona (pesa decenas de megas) |
| `youtube/criterio-youtube-{es,en}.mp4` | Igual, el de Criterio completo | El canal de YouTube; no se versiona |
| `linkedin/criterio-hoja-es.mp4` | Vertical 4:5, 1080×1350, H.264, poco más de un minuto | La hoja para la dirección, animada, para el post de LinkedIn; no se versiona |
| `linkedin/criterio-equipos-{es,en}.mp4` | Vertical 4:5, 1080×1350, H.264, poco más de un minuto | «Nuestros equipos de agentes» ([`src/equipos.jsx`](src/equipos.jsx)): cada familia como un equipo en su cancha —sus agentes con su posición, lo que hace, los países y las industrias de sus pruebas— desde lo que publica el portal; para el post de LinkedIn; no se versiona |
| `linkedin/criterio-metodo-{es,en}.mp4` | Vertical 4:5, 1080×1350, H.264, unos dos minutos | «Un agente no es un prompt» ([`src/metodo.jsx`](src/metodo.jsx)): cómo se diseña, se construye, se prueba y se despliega un agente, con los archivos y los comandos reales de la CTO; cada recorte sale de `src/metodo.json`, que escribe [`metodo_datos.py`](metodo_datos.py) desde el repositorio. Se graba con `PIEZAS=metodo`; no se versiona |
| `linkedin/criterio-cto-anuncio-{es,en}.mp4` | Vertical 4:5, 1080×1350, H.264, poco más de un minuto y medio | «La CTO, con su equipo de agentes» ([`src/cto.jsx`](src/cto.jsx)): el resumen de negocio de la CTO, de la pregunta del comité a la plataforma, con los datos del portal y de `src/metodo.json`. Se graba con `PIEZAS=cto`; no se versiona |
| `linkedin/agentes-2026-{es,en}.mp4` | Vertical 4:5, 1080×1350, H.264, poco más de un minuto y medio | «Cómo se construye un agente en 2026» ([`src/practicas.jsx`](src/practicas.jsx)): nueve prácticas para construir un agente, tomadas del *2026 Agentic Coding Trends Report* de Anthropic, con la fuente en pantalla; educativo, con la firma al final. Se graba con `PIEZAS=practicas`; no se versiona |
| `linkedin/agente-archivo-por-archivo-{es,en}.mp4` | Vertical 4:5, 1080×1350, H.264, unos dos minutos y medio | «Cómo se construye un agente, archivo por archivo» ([`src/ciclo.jsx`](src/ciclo.jsx)): las seis etapas de *The AI-Native SDLC Playbook* de Anthropic y, en cada una, la capacidad del agente con el archivo que la hace posible (intent.md, spec.md, plan.md, CLAUDE.md, SKILL.md, hooks, subagentes, evals, REVIEW.md, managed settings, bands.yaml). Los ejemplos de archivo son propios; la fuente va en pantalla. Se graba con `PIEZAS=ciclo`; no se versiona |
| `uso/tomas/<familia>-es/criterio-<familia>-uso-{es,en}.mp4` | Horizontal 16:9, 1920×1080, H.264, entre dos y cinco minutos | El video de uso de cada familia: una sesión real de Claude Code, acelerada; el de inglés, la misma sesión —en español— con los textos en pantalla en inglés. Se arma con [`uso/`](uso/README.md) y no se versiona |

**La transcripción de cada video**, para quien no lo ve, está en [`transcripciones/`](transcripciones/):
el texto que hay en pantalla, en el orden en que aparece y con su minuto. `TRANSCRIBIR=1` la saca de la
misma página que graba el video, sin grabarlo, así que dice lo mismo: cada bloque de texto queda con
lo último que mostró, de modo que una cifra que cuenta queda con su valor y un texto que se escribe
solo, completo. Una transcripción corresponde al video que se subió: se vuelve a sacar con los mismos
datos con que se grabó, y cada vez que el video se vuelve a grabar. La de cada video de uso la saca [`uso/transcribir.py`](uso/transcribir.py), del guion y el montaje del video.

**El título, la descripción y las etiquetas de cada video en YouTube** no se escriben en YouTube Studio: los
genera [`scripts/youtube.py`](../../scripts/youtube.py) en [`youtube_catalog.json`](youtube_catalog.json), en español
o en inglés —el idioma del video— y su traducción al otro, desde lo que ya está en el repositorio: cada video publicado de
[`videos.json`](videos.json), sus capítulos del segundo en que aparece cada pantalla en su transcripción, el rol, las
áreas, con qué se integra cada una y los agentes de su `familia.json`, los países de su material de pruebas y la frase
estándar de anonimato de [`docs/anonimato.json`](../anonimato.json). `--check`, en la verificación, falla si el
catálogo no es el que sale del repositorio o no cumple las reglas de YouTube. [`sync_youtube.py`](sync_youtube.py)
lo sube: lo corre el dueño del canal en su equipo, con su propia autorización; sin `--aplicar` solo muestra qué
cambiaría. Un video recién grabado va a [`por_subir.json`](por_subir.json), con su archivo, su título y su
transcripción, sin identificador: `sync_youtube.py --subir --aplicar` lo sube, anota su identificador en `videos.json`,
rehace el catálogo, sincroniza el canal y, con `--portal`, regenera los videos del portal; deja un commit en cada
repositorio. `python3 scripts/youtube.py --medir` anota la duración de cada video desde su mp4.

**Los videos retirados** van en [`retirados.json`](retirados.json), con su motivo y el que los reemplaza:
`sync_youtube.py` los pasa a privado y los saca de las listas. Borrarlos para siempre pide `--borrar` y escribir el
identificador de cada uno en la terminal.

**El video del alcance** es el mapa de [`src/mapa.jsx`](src/mapa.jsx) en horizontal (`PIEZAS=mapa-ancho`,
1920×1080, en `youtube/criterio-mapa-youtube-{es,en}.mp4`): el mismo que va a LinkedIn en vertical, para YouTube y
para la página de agentes, que lo muestra en lugar del de Criterio en cuanto está en `videos.json` (`alcance`).

`FAMILIAS=cfo,clo` graba solo esas (`criterio`, el de Criterio); `PIEZAS=youtube` solo el video de YouTube de cada familia (o `video`, `gif`, `criterio`, `hoja`, `equipos`);
`IDIOMAS=es` solo ese idioma. `EQUIPOS=cae,cdo` graba, en lugar de todos los equipos, solo esos, con la portada de los equipos nuevos:
`linkedin/criterio-equipos-nuevos-{es,en}.mp4`, para el post que los anuncia.

**El video de YouTube** ([`src/youtube.jsx`](src/youtube.jsx), en [`youtube.html`](youtube.html))
dura unos noventa segundos, una idea por pantalla, en el orden de la página de la familia: un
hallazgo de los datos de prueba que se escribe solo; el rol, lo que hace cada función y con qué se
integra; dónde se probó —el mapa que se enciende país por país, con sus industrias—; los agentes;
las tareas que hoy hace el equipo y que los agentes preparan; la evidencia —el piso, lo que detecta
cada función, los controles y los defectos—; cada agente escribiendo lo que encontró; Rostrum; y los
tres pasos de la instalación, sin la versión, que cambia con cada liberación. Solo los rótulos, los tiempos y qué agente abre se
escriben ahí: los textos y las cifras son los que el portal publica del repositorio —`nivel_c` de
cada `familia.json`, las rondas, la hoja de ruta, la impresora, los países, las industrias, el
mapa, la calculadora, las capturas de Rostrum de cada agente y la instalación—, y `grabar.mjs`
trae esos archivos del portal, igual que el componente de la impresora. Se dibuja cuadro por cuadro
(30 por segundo): la página pone cada animación, también los gestos de los robots, en el segundo
exacto de cada cuadro, así que sale parejo en cualquier máquina. La PMO todavía no tiene el suyo:
el portal no publica sus agentes en una tabla como las de las demás.

Si cambia el texto de la impresora, se cambia en `familia.json`, el portal lo vuelve a publicar y se vuelve a grabar. No
se edita ni el GIF ni el video a mano, y [`graficos.py`](../img/graficos.py) no dibuja
la impresora: dos guiones de la misma escena terminan diciendo cosas distintas. (Sí dibuja la
tarjeta animada de cada agente, con los mismos gestos de `robots.py`.)

La tarjeta final de cada video lleva las cifras de la evidencia publicada: la PMO, de
[`tests/evidencias/rondas/`](../../tests/evidencias/rondas); la CFO, de
[`tests/evidencias/familias/cfo/`](../../tests/evidencias/familias/cfo) y de su material. Están en
`src/main.jsx`; si cambian, se cambian ahí.

Pide ffmpeg en el `PATH`. `CHROMIUM` apunta a otro navegador si no se usa el de
Playwright. Los cuadros intermedios quedan en `cuadros/`, que no se versiona.

**La hoja animada** ([`src/hoja.jsx`](src/hoja.jsx), en [`hoja.html`](hoja.html)) cuenta lo mismo que la
hoja para la dirección del portal y en su orden: el título; cada área con su robot, lo que hacen sus
agentes en la operación, en la gerencia y lo que le llevan al nivel C, y lo que encontraron en las
pruebas; los países, que se encienden y se nombran; las industrias con más pruebas y la cuenta de todas; los
estándares globales; la normativa de cada país, contada desde las portadas de la CFO y la CLO; la efectividad mínima
y las descargas diarias; y la invitación. Sus textos salen del mismo JSON que escribe la hoja
(`difusion/criterio-2-7-0/una-pagina.json` del portal, que grabar.mjs trae); los países, las industrias,
el mapa, los pisos y las descargas, de sus dueños. Si alguna familia queda por debajo del umbral de
estable, el video no se graba. Va en español: `PIEZAS=hoja FAMILIAS=criterio IDIOMAS=es`.

**El video de Criterio** ([`src/criterio.jsx`](src/criterio.jsx), en [`criterio.html`](criterio.html))
sigue la página de agentes: qué es, la pirámide de hoy y la de ahora, las familias que corren hoy,
dónde se probó, las descargas, la evidencia de cada familia, cómo se despliega, hacia dónde va —el
mapa de la empresa por capas— y la invitación a instalar. Las descargas son solo el promedio diario
desde el lanzamiento: un total o una fecha envejecen al día siguiente. Las calcula
`scripts/descargas.py resumen` sobre la rama `descargas` (o el CSV de `DESCARGAS`); sin ellas, el
video no se graba. Tampoco lleva versión, cuántas familias faltan ni cuáles siguen: la versión cambia
con cada liberación, y el mapa es dirección, no un número cerrado ni un orden comprometido. Los textos que comparte con la página
(el titular, la pirámide y las etapas) están en `components/agents/agentsTextos.ts` del portal. El
reloj de los dos videos está en [`src/tiempo.jsx`](src/tiempo.jsx).
