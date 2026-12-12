---
description: Convierte lo que excede tu autoridad en una decisión formulada — pregunta cerrada, opciones con su costo, y qué pasa si nadie decide / Turns what exceeds your authority into a framed decision — a closed question, options with their cost, and what happens if no one decides
argument-hint: "[qué se escala] o vacío para lo que ya está marcado / [what is escalated] or empty for what is already marked"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
model: sonnet
---

# /pm-escalate — El escalamiento con la decisión formulada

> **Dónde está la configuración:** `.criterio/proyecto/<código>/config.json`, en la carpeta donde corre la sesión; con un solo proyecto configurado es ese, con varios el del código que viene en el argumento. La escribe `/criterio-project:pm-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `portafolio.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF.

## Antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Para qué existe

Un escalamiento mal formulado vuelve. *«Necesitamos definición sobre el proveedor»* no es
una decisión: es un tema, y un comité no decide temas — los discute veinte minutos y los
deja para la próxima sesión.

Este comando convierte lo que excede tu autoridad en **algo que se puede responder con
una palabra.** Es la diferencia entre subir un problema y subir una decisión, y es lo que
hace que el comité sirva para algo.

## Invocación

```
/pm-escalate                       lo que ya está marcado como escalable
/pm-escalate el switch del proveedor
/pm-escalate cambio 2026-11-18     un cambio, con su efecto calculado
```

## Qué escala, y qué no

No todo lo que molesta escala. Aplica **raid-taxonomy** y su criterio, que es el mismo de
la PMO para que las dos partes usen la misma vara:

| Escala | No escala |
|---|---|
| Excede la autoridad declarada del gerente en el acta | Lo que puedes decidir tú, aunque sea incómodo |
| Afecta a otro proyecto o a otra área | Lo que solo te afecta a ti y tiene solución dentro del proyecto |
| Dos períodos sin movimiento con doliente fuera del proyecto | Lo que se movió esta semana |
| Mitigación vencida sin evidencia | Un riesgo abierto que todavía tiene plan vigente |
| Compromiso reprogramado tres veces | Un vencido que se destraba con una llamada |

**Si no encuentras la autoridad declarada en el acta, ese es el primer punto que escala**,
y no el que venías a subir: un gerente que no sabe qué puede decidir escala todo o no
escala nada.

## Flujo

**1. Formula la decisión como pregunta cerrada.** Es el paso entero. Si la pregunta no se
puede responder con *sí*, *no* o *la opción B*, no está lista.

> No: *«Necesitamos definición sobre el proveedor.»*
> Sí: *«¿Se acepta la propuesta del proveedor a 45 días con sobrecosto de X, o se cambia
> de proveedor y el cierre se corre al 30 de abril?»*

**2. Pon las opciones con lo que cuesta cada una**, en las tres dimensiones. Aplica
**governance-artifacts**. Una opción sin costo declarado es una opción que alguien va a
elegir por conveniencia.

**3. Si lo que se escala mueve una fecha, calcula el efecto. No lo describas.**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" impact --state <estado> --code <tu proyecto> --days <días>
```

Devuelve **los hitos tuyos por los que pasa el cambio**, y **qué otros proyectos quedan
alcanzados** —directa e indirectamente—, con su gerente, cuáles no pueden sostener su
fecha y por cuántos días, y qué dependencia nunca se confirmó con el otro lado.

Eso último es lo que convierte un escalamiento en una conversación corta: llegar al comité
sabiendo **a quién hay que llamar** vale más que llegar con el problema bien descrito.

**Lo que ese cálculo no dice, y no se inventa: cuántos días se mueve cada proyecto
alcanzado.** Necesita holgura por actividad, y la ficha no la tiene.

**4. Di quién tiene la facultad.** Contra la autoridad declarada. Un punto dirigido a
quien no puede decidirlo se devuelve, y haber perdido el comité es lo de menos: lo caro es
que se decidió y no valía.

**5. Di qué pasa si no se decide hoy**, con fecha. *«Se atrasa»* no sirve; *«el 27 de
noviembre vence la oferta y el precio se renegocia»* sí. **Sin esta línea el punto se
aplaza, siempre.**

**6. Di qué recomiendas, y por qué.** Escalar no es abstenerse. El comité decide, y tú
eres quien conoce el proyecto: una recomendación con su razón acelera la decisión y deja
escrito qué se sabía en ese momento.

## Salida

```markdown
## Para decisión — [proyecto] · [fecha]

### [La pregunta, cerrada]

**Quién decide:** [según el acta] · **Si no se decide hoy:** [consecuencia, con fecha]

| Opción | Alcance | Tiempo | Costo |
|---|---|---|---|

**Recomiendo:** [cuál] — [por qué, en una línea]

### A quién alcanza
| Proyecto | Gerente | ¿Sostiene su fecha? | Dependencia confirmada |

### Mis hitos por los que pasa
| Hito | Fecha vigente | En cuántos días |

### De dónde sale esto
[La cita de cada dato: el acta que declara la autoridad, la minuta donde se dijo, el
documento del proveedor.]
```

**Si lo que traías no escala, dilo y no armes el paquete:** *«esto está dentro de tu
autoridad según el acta del [fecha]»*. Es más útil que subirlo, y evita el escalamiento que
vuelve con un *«eso lo decide usted»*.

## Lo que este comando no hace

- **No escala solo.** Produce el paquete; llevarlo al comité es tuyo.
- **No decide**, y tampoco decide por omisión: si el comité no responde, el punto sigue
  abierto y vuelve a aparecer con los días que lleva.
- **No estima los días que se mueve cada proyecto alcanzado.** Ver el paso 3.
- **No le escribe al gerente del otro proyecto.** Te dice su nombre; la llamada es tuya, y
  casi siempre esa llamada resuelve el punto antes del comité.

## Después

Si el comité decide, ofrece registrarlo: la decisión con su fecha y su documento entra a la
ficha, y con ella se cierra el ítem del RAID que la originó. Y si el cambio mueve la línea
base, eso es control de cambios, no un escalamiento: se registra aparte y **la línea base
anterior no se toca.**

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida --state <estado> --what pm-escalate \
    --salida <estado>/corridas/salida-pm-escalate.md \
    --caso <código del proyecto, el de la configuración> \
    --nota "qué produjo, y qué dijo que no sabía"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` deja `<estado>/corridas/<fecha>-pm-escalate.md`: cuánto tardó, sobre cuántos casos, qué señales estaban abiertas, y la nota.
