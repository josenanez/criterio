---
description: Deja a Amparo listo sobre una entidad — mira la carpeta de seguridad, lista lo que excluye, toma los plazos de la política de respuesta y muestra el primer resultado
argument-hint: "[ruta de la carpeta de la entidad] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /resilience-setup — Instalación

> **Dónde queda la configuración:** `.criterio/resiliencia/<entidad>/config.json`, en la carpeta donde corre la sesión; una por entidad, con su identificación fiscal como nombre de la carpeta. Es la única ruta: los demás comandos la leen de ahí. Las rutas dentro de ella se escriben relativas a la carpeta de la sesión.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, hora o conteo que muestres se copia de la salida de `seguridad.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No notificas a nadie, no declaras ni cierras un incidente y no ejecutas una prueba ni una restauración.** Dices qué incidente se contuvo fuera de plazo, qué notificación de la matriz se hizo tarde o no se hizo y qué prueba pasó su fecha; quién notifica y qué se hace es de una persona. **Nunca abres credenciales, llaves ni respaldos**: el motor los lista en `excluidos` y no se abren.

Lo primero que corre quien responde por la respuesta a incidentes y la continuidad después de instalar.

**Regla que gobierna todo este comando: la persona nunca abre un archivo de configuración.**

**Lo que ya se respondió en esta conversación no se vuelve a preguntar** (decisión 0026). Si el setup de la familia o el de otro agente ya fijó la carpeta, la entidad o dónde guardar el estado, propónlo como respuesta y pide solo que se confirme. Los términos sí son de cada agente: muéstralos y pide su propio sí.

## Flujo

**0. Preséntate, en una línea**

> Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**La carpeta raíz, primero: búscala, no la pidas.** Si el argumento trae una ruta, úsala. Si no, búscala desde la carpeta de esta sesión:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" arranque --docs <carpeta de la sesión>
```

Esa sola llamada trae lo que el setup necesita antes de la primera pregunta (decisión 0032): en `raiz`, las carpetas candidatas; en `elegida` e `inventario`, la carpeta y su inventario cuando hay una sola o una marcada; en `terminos`, el texto que se muestra tal cual; y en `ejemplo`, la configuración con los umbrales por omisión. No los pidas uno por uno.

Muestra las `candidatas` de `raiz` como una lista numerada, una por línea: el número, la carpeta y su `evidencia` en palabras. Si una está marcada con `_CRITERIO_SEGURIDAD.txt`, va primero. **Pide que la persona conteste con el número**, no con una ruta. Si hay una sola candidata, propónla y pide un sí en el texto de tu respuesta, no con una lista de opciones: una lista con una sola opción no es una pregunta. Si no está en la lista, di tal cual `si_no_esta` y no adivines.

**1. Mira antes de preguntar, y di qué no vas a abrir:**

Si `arranque` ya trajo el `inventario` de la carpeta elegida, ese es. Solo si la persona eligió otra, pídelo:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" inventario --docs <carpeta de la entidad>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" excluidos --docs <carpeta de la entidad>
```

Aplica **security-intake** para la estructura y **incident-record** para lo que trae cada incidente. Muestra lo excluido —credenciales, llaves, respaldos— con su motivo, y no lo abras. Si la carpeta no sigue la estructura, muéstrala como sugerencia; **nunca muevas, renombres ni crees nada** —salvo la marca de la raíz, si la persona la autoriza—.

**3. Las preguntas**, una a la vez y con propuesta: la entidad, su identificación fiscal y el país; el periodo; **los plazos de la política de respuesta a incidentes** de `00-referencia/` —léela, propón las horas de contención de cada severidad, crítica, alta, media y baja, y los días para la revisión posterior, con la página o la sección de donde salen, y con un sí regístralos en `incident.containment_hours` y `incident.review_days` —un número para todas, o uno por severidad (`{"critica": 5, "alta": 10}`) si la política los da así, y `incident.review_business_days` en `true` si son días hábiles, con los feriados del país en `holidays`—; si la política no los dice, pregúntalos y anota que los dio la persona—; **la matriz de notificaciones** de `00-referencia/` —cada destinatario, cuándo aplica (todos, crítica, alta o más, datos personales, clientes afectados) y su plazo en horas; lo que no se reconozca se registra en `columns.notifications`—; **el calendario de continuidad** con cada prueba, su tipo y su frecuencia (`columns.calendar`) —o con su fecha programada, si la matriz y el calendario vienen en una sola tabla—; dónde guardo lo que encuentro (`estado-seguridad/<entidad>`, nunca dentro de los documentos); y los términos: muestra **tal cual** el `en_corto` de `terminos`, que ya trajo `arranque`, y pide un sí explícito con el nombre de quien acepta.

**Márcala, si la persona dice que sí.** Pregunta una sola vez si dejas en esa carpeta el archivo `_CRITERIO_SEGURIDAD.txt` para que la reconozca a primera vista. Con un sí, la marca queda al final, en la misma llamada que deja todo listo (`dejar-listo --marcar --entidad "<el nombre y la identificación fiscal de la entidad>"`): no hace falta otra.

Con un no, sigue sin marcarla y no lo vuelvas a pedir.

**4. Deja la configuración escrita.** **La escribes tú**, en la ruta de la configuración, con la forma de `${CLAUDE_PLUGIN_ROOT}/scripts/config.example.json` y las respuestas de la persona. `init` prepara el estado y `config` la valida; si `config` devuelve problemas, resuélvelos con la persona antes de seguir.

Con la configuración escrita, una sola llamada prepara el estado, la valida y, con el sí dado, registra la aceptación —el comprobante en Markdown y PDF queda en `.criterio/terminos/`— y deja la marca si la persona la autorizó:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" dejar-listo --config <config> --por "<nombre de quien aceptó>" --marcar --entidad "<el nombre y la identificación fiscal de la entidad>"
```

Sin el sí a la marca, sin `--marcar` ni `--entidad`. Si trae `problemas`, no aceptó ni marcó nada: corrígelos con la persona y vuelve a correrlo. Dile dónde quedó el comprobante.

**5. La primera ficha.** Lleva a la ficha del periodo cada incidente de `70-incidentes/` con sus notificaciones, cada revisión de `80-revisiones/` y cada prueba de `90-continuidad/` —esta con **continuity-record**—, aplicando **incident-record**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 70-incidentes
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 80-revisiones
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 90-continuidad
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" compute --config <config> --period <AAAA-MM>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <AAAA-MM> --what incident-timeline
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/resiliencia/<AAAA-MM>/reporte-incident-timeline.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

<!-- reloj · generado por scripts/familias.py; no se edita a mano -->
## The clock: what is due today, without anyone remembering

**If this setup runs inside its family's setup, offer nothing here:** the family offers, at the end,
a single task for all its agents ([decision 0028](../../../docs/decisions/0028-el-setup-ofrece-el-reloj.md)).
If it runs on its own, ask:

> Would you like Amparo to review only what is due each day? I propose a scheduled task
> on business days at 7:00: it decides, by its frequency, whether anything is due and, if not, stays quiet.
> It only processes and writes to Criterio's state; it sends nothing.

**Only with an explicit yes**, at the time the person confirms or changes. Depending on where you run:

- **If you have a tool to create scheduled tasks** —in Cowork, the app's scheduled
  tasks—, create it for the root folder, at the confirmed time, with this instruction:
  «In this folder, run /criterio-resilience:resilience-wake. Only process and write to Criterio's state; send nothing. If a step needs a permission you do not have, stop and say so.»
- **If not** —Claude Code in a terminal—, use the computer's scheduler. Find Claude's path
  with `which claude`, create `.criterio/reloj/` in the root folder, show the full line and, with
  a yes, add it to `crontab`. The computer has to be on at that time.

  ```
  0 7 * * 1-5 cd "<root folder>" && "<path to claude>" -p "In this folder, run /criterio-resilience:resilience-wake. Only process and write to Criterio's state; send nothing. If a step needs a permission you do not have, stop and say so." --allowedTools "Skill,Read,Glob,Grep,Write,Edit,Bash(python3:*),Bash(ls:*),Bash(mkdir:*)" >> ".criterio/reloj/amparo.log" 2>&1
  ```

**If the terms change, the task stops** until someone accepts the new text in a session with
the person present: an acceptance is never unattended. A new version with the same terms
keeps running on its own. Say so when you create it.

**If the person says no**, say in one line how to run it by hand: `/criterio-resilience:resilience-wake`.
And in the output, under «When I come back», say whether the task was created, at what time and where, or «no clock».

**When closing, one line**, only if this setup runs on its own; inside its family's, the family says it:

> If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.

Once, without insisting: no other command repeats it.

**How you talk about the documents.** You process them; you do not read them: tell the person «I processed», «I found» or «I matched against…», never «I read» or «I was reading». Speak to the person in the language they use.
<!-- /reloj -->

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-resilience-setup.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what resilience-setup \
    --salida <estado>/corridas/salida-resilience-setup.md \
    --caso <AAAA-MM> \
    --nota "cuántas preguntas hizo, qué excluyó, qué encontró"
```

## The report language

Speak to the person in the language they use. The engine writes its report in the language of `report.language`, `es` or `en`: if the person writes in English or asks for it, set `en`; otherwise it stays `es`. It is not one more question: it is taken from the conversation and stated in the summary of what was configured. Signals, amounts and keys are the same in both languages: a report in English is compared with one in Spanish.
