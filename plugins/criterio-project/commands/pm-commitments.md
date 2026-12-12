---
description: Quién prometió qué y para cuándo, qué venció sin evidencia, y qué se viene reprogramando reunión tras reunión / Who promised what and by when, what expired without evidence, and what keeps being rescheduled meeting after meeting
argument-hint: "[ruta de una minuta] o vacío para revisar todo lo abierto / [path to minutes] or empty to review everything open"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
model: sonnet
---

# /pm-commitments — El compromiso dicho y no cumplido

> **Dónde está la configuración:** `.criterio/proyecto/<código>/config.json`, en la carpeta donde corre la sesión; con un solo proyecto configurado es ese, con varios el del código que viene en el argumento. La escribe `/criterio-project:pm-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `portafolio.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF.


## Lo primero, antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Para qué existe

**Ninguna herramienta que un gerente de proyecto use hoy hace esto.** Las reuniones
están llenas de *«yo lo tengo para el viernes»*, y el viernes no se acuerda nadie. No
está en el plan, porque no es una tarea del cronograma. No está en el acta, porque el
acta la escribió alguien de memoria dos días después. Está dicho, y se perdió.

Esta es la función central de Samuel y la razón por la que existe.

## Invocación

```
/pm-commitments                          revisa todo lo abierto
/pm-commitments 30-reuniones/2026-11-13-comite.md   extrae de una minuta
/pm-commitments Rubén                    lo de una persona
```

## Flujo

**1. Si hay una minuta en el argumento, extrae de ahí.** Aplica
**commitment-tracking**. De cada compromiso sacas **cuatro cosas, y las cuatro llevan
cita**: quién, qué, para cuándo, y de qué documento salió.

Reglas que no se negocian, todas del skill:

- **Quién es una persona, no un área.** *«Tecnología lo revisa»* no es un compromiso:
  es una intención. Regístrala como tal o déjala fuera, pero no le inventes doliente.
- **Un compromiso sin fecha se registra con `due_date: no_declarada`**, no se descarta y
  no se le inventa una. No puede estar vencido, y **por eso mismo es el que desaparece
  de los informes** — se cuenta aparte, siempre.
- **No conviertas en compromiso lo que es una decisión.** *«Se acordó usar el switch
  interoperable»* es una decisión; *«Rubén entrega el documento el 9»* es un compromiso.

**2. Si el compromiso ya existía, no lo dupliques: actualízalo.** El mismo doliente
sobre lo mismo con fecha nueva **es el mismo compromiso reprogramado**. La primera
promesa queda en `original_due_date` y **no es una entrada** de `reschedules`; Si se prometió «por definir», el día que después se le pone es su primera fecha —va en `original_due_date`—, no una reprogramación. cada
promesa nueva agrega una entrada con su fecha, y `due_date` pasa a ser la vigente. Dos
fechas son una reprogramación; tres, dos:

```json
"due_date": "<la vigente>",
"original_due_date": "<la de la primera promesa>",
"reschedules": [{"due_date": "<cada fecha nueva>", "stated_on": ..., "source": ...}]
```

Esto es lo que separa un seguimiento útil de una lista que crece. Tres entradas sueltas
son tres compromisos vencidos; **una entrada con tres reprogramaciones es un bloqueo que
nadie ha nombrado**, y es información distinta.

**3. Recalcula. No cuentes tú.**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" compute --state <estado> --config <archivo>
```

**Si trae `record_issues`, corrige esa parte de la ficha y vuelve a calcular.** El script
no reescribe la ficha —tiene un solo escritor, que eres tú—: dice qué quedó contra la
regla y cómo va. Una ficha con `record_issues` no se da por terminada.

Devuelve `commitments_overdue`, `commitments_undated` y `commitments_rescheduled` con
las veces y las fechas. **Si un número de tu salida no sale de ahí, está inventado.**

**4. Ordena por lo que necesita a alguien, no por fecha.**

El orden es: lo reprogramado tres veces primero —porque es lo único que no se arregla
solo—, después lo vencido sin evidencia, después lo que vence esta semana, y al final lo
que no tiene fecha.

**5. Cierra lo que tenga evidencia.**

Un compromiso se marca cumplido **contra un documento**, no contra la palabra de nadie:
un acta de recibo, un correo de entrega, el entregable en el expediente. Sin documento
sigue abierto, y eso se dice: *«Rubén dice que lo entregó; no hay nada en el expediente
que lo respalde»*.

## Salida

```markdown
## Compromisos — [proyecto] · al [fecha]

### Se viene reprogramando
[Solo si hay. Con las veces, las fechas y quién. Esto va primero.]

> **[Quién]** · [qué]
> Prometido para el [fecha], y antes para el [fecha], y antes para el [fecha].
> **Tres veces no es un problema de seguimiento: es un bloqueo que nadie ha nombrado.**

### Vencidos sin evidencia
| Quién | Qué | Prometido para | Hace |

### Vencen esta semana
| Quién | Qué | Para cuándo |

### Sin fecha
| Quién | Qué | Dicho el |
[No pueden estar vencidos. Se cuentan aparte para que no desaparezcan.]

### Cerrados desde la última revisión
[Con el documento que los cierra. Si no hay ninguno, se omite la sección.]
```

**Si no hay nada en ninguna categoría, una línea:** *«[N] compromisos abiertos, ninguno
vencido y ninguno reprogramado.»* Y se acaba. No produzcas un informe para decir que no
hay novedad.

## Lo que este comando no hace

- **No le escribe a nadie.** Produce la lista; quien persigue un compromiso es el
  gerente, porque perseguirlo es una conversación y no un recordatorio.
- **No juzga por qué no se cumplió.** *«El equipo estaba atendiendo una incidencia»* es
  una razón que puede ser buena, y valorarla es del gerente.
- **No marca cumplido lo que nadie documentó.** Ver el paso 5.

## Después

Si hay algo reprogramado tres veces, **ofrece formularlo como decisión para el comité**:
qué se pide, qué pasa si no se decide, y quién tiene la facultad. Eso excede la
autoridad del gerente y por eso sube.

Y si algún compromiso cambió lo que la ficha decía, ofrece `/pm-publish` para que la PMO
lo vea.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida --state <estado> --what pm-commitments \
    --salida <estado>/corridas/salida-pm-commitments.md \
    --caso <código del proyecto, el de la configuración> \
    --nota "qué se reprogramó y a quién alcanza"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` cuenta lo que hay que contar y deja `<estado>/corridas/<fecha>-pm-commitments-<n>.md`: qué encontró por señal, cuánto tardó, y cuántos hallazgos más o menos que la vez anterior.
