---
description: Lo que toca hoy en tu producto — la revisión del registro, el comité, y lo que cruzó un umbral sin que nadie hiciera nada / What is due today in your product — the register review, the committee, and what crossed a threshold without anyone acting
argument-hint: "[AAAA-MM-DD para simular otro día] / [YYYY-MM-DD to simulate another day]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
---

# /product-wake — Lo que toca hoy

> **Primero, antes que todo lo demás —antes de `corrida-inicio` y de los términos—, una sola llamada:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" due --config .criterio/producto/<código>/config.json --what product-wake --registrar` (el código es el del argumento; con uno solo configurado, ese)
> **Si `callado` es verdadero, el motor ya dejó la corrida registrada: muestra su `linea` y termina ahí**, sin otra llamada. Si no, sigue con lo de abajo; si trae `terminos_vigentes` falso, aplica primero la regla de los términos.

> **Dónde está la configuración:** `.criterio/producto/<código>/config.json`, en la carpeta donde corre la sesión; con un solo producto configurado es ese, con varios el del código que viene en el argumento. La escribe `/criterio-product:product-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `producto.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF.
> Este es el comando que invoca el reloj, no la persona. Puede correr sin nadie mirando.

## Antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Para qué existe

Un comando espera a que lo llamen. **Un agente no.**

Y un registro de producto tiene una propiedad que ni un portafolio ni un proyecto tienen:
**sus hallazgos aparecen solos.** Nadie hace nada, el calendario se mueve, y el
requerimiento que llevaba cincuenta y nueve días sin decidirse llega a sesenta. El supuesto
de marzo sigue sin verificarse. La entrevista que sostenía la definición cumple doce meses.

Nadie va a abrir una sesión para preguntar si eso ya pasó. **Por eso este comando existe.**

## Flujo

**1. Pregunta qué toca.** La decisión es aritmética de fechas, así que no la tomes tú:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" due --state <estado> --config <archivo>
```

Devuelve `due`, `quiet`, `detail` y `next_wake`.

**2. Si `quiet` es verdadero, termina aquí.** Una línea: qué revisaste y cuándo vuelves.
**No produzcas un informe para decir que no hay novedad.**

**3. Si toca `crossed`** — es lo primero, y es lo único de este comando que no existiría si
alguien estuviera mirando. `detail.crossed` dice qué señales cruzaron desde el corte
anterior. Recalcula, y reporta **solo esas**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" compute --state <estado> --config <archivo> --fichas <fichas>
```

Aplica el orden de lectura de **product-health**, y su regla: lo que ya estaba en el corte
anterior **no se vuelve a reportar**. Un agente que repite el mismo hallazgo cada semana
enseña a ignorarlo.

Para cada una, la acción concreta, no el diagnóstico:

- **`requirement_undecided`** → *quién tiene la facultad de decidirlo*, que casi siempre es
  el dato que falta. Ofrece llevarlo al comité.
- **`assumption_unverified`** → **qué haría falta para verificarlo**, y si ya pasó el punto
  en que conviene tratarlo como riesgo, dilo: aplica **assumption-tracking**.
- **`evidence_stale`** → qué afirmación de la definición se queda sin sustento, no solo qué
  documento envejeció.

**4. Si toca `review`** — la revisión del registro contra la carpeta. Aplica
**document-intake** para saber qué hay que releer. Si aparecieron documentos de
descubrimiento nuevos, ofrece `/product-discovery`; si cambió la definición, ofrece
`/product-definition`.

Y haz la única revisión que nadie hace por su cuenta: **confirma las trazas.** Con las
fichas a la vista, `trace_not_confirmed` dice si un proyecto que decía ejecutar tu producto
dejó de decirlo — y eso cambia sin que nadie te avise, porque lo escribe otro. **Sin la
carpeta de fichas, ninguna traza se da por confirmada, y se dice así.**

**5. Si toca `report`** — el comité de producto, con su anticipación. Lleva lo que necesita
decisión y nada más: lo que lleva meses sin decidirse, lo aceptado que nadie está
construyendo, y las contradicciones entre lo que el negocio declara y lo que los datos
miden. Lo demás va al anexo.

**6. Deja constancia de lo que corriste.** Sin esto, mañana vuelve a tocar lo mismo:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" ran --state <estado> --what review
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" snapshot --state <estado>
```

**El corte es obligatorio**, no opcional: es contra él que la corrida siguiente sabe qué es
nuevo. Sin corte, `crossed` no puede existir y este comando pierde su razón de ser.

**7. Cierra diciendo cuándo vuelves**, con la fecha de `next_wake`.

## Salida cuando no hay novedad

```markdown
Revisé el registro: [N] requerimientos, nada cruzó un umbral desde el [fecha]. Vuelvo el [fecha].
```

## Salida cuando sí hay

```markdown
## [producto] · [fecha]

**Desde el [fecha del corte anterior]:** [N] señales nuevas

### Cruzó un umbral sin que nadie hiciera nada
| Qué | REQ | Cuánto lleva | Qué se necesita | Quién |

### Las trazas
[Solo lo que cambió del lado del proyecto. Si no cambió nada, se omite.]

### Del descubrimiento
[Documentos nuevos, y si traen algo que el registro no tiene.]

**Vuelvo el [fecha].**
```

## Lo que este comando no hace

- **No decide nada**, ni siquiera corriendo solo. Lo que lleva sesenta días sin decidirse
  sigue sin decidirse cuando este comando termina: lo que cambia es que ahora tiene nombre,
  días y un dueño a quien preguntarle.
- **No verifica supuestos.** Dice cuál falta y qué haría falta para verificarlo.
- **No le escribe a nadie**, ni al doliente de un requerimiento, ni al gerente del proyecto
  cuya ficha dejó de nombrar tu producto. Eso es una conversación.
- **No toca la ficha de ningún proyecto.** La lee, y cuando no coincide con tu registro
  reporta el desacuerdo.

## Cómo se programa

El setup ofrece ponerlo en un reloj y lo crea solo con un sí (decisión 0028). Si no se creó ahí, el reloj vive fuera del plugin.

**Claude Cowork** — una tarea programada que invoque este comando con la cadencia que salió
de `/product-setup`. **Semanal alcanza**: los umbrales de un producto se miden en meses, y
una corrida diaria sobre un registro que se mueve poco es ruido con puntualidad.

**Claude Code** — el programador del sistema operativo invocando Claude en modo no
interactivo con este comando. Da la línea exacta para su sistema y **di qué se necesita
para que funcione sin nadie delante**: que la sesión pueda correr sin aprobar cada paso, y
que las carpetas del producto y de las fichas estén montadas cuando el reloj dispare.

**Si la organización no quiere corridas desatendidas**, dilo sin discutir: este comando
también sirve corrido a mano antes del comité, y la cadencia sigue diciendo qué toca. Lo
que se pierde es justo lo que más cuesta ver a mano — que algo cruzó un umbral mientras
nadie miraba.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida --state <estado> --what product-wake \
    --salida <estado>/corridas/salida-product-wake.md \
    --caso <código del producto, el de la configuración> \
    --nota "qué produjo, y qué dijo que no sabía"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` deja `<estado>/corridas/<fecha>-product-wake.md`: cuánto tardó, sobre cuántos casos, qué señales estaban abiertas, y la nota.
