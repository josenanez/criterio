---
description: La cadena requerimiento → decisión → proyecto → entregable, y las dos brechas que nadie encuentra solo — lo decidido que nadie construye, y el proyecto cuya ficha dice que está haciendo otro producto / The requirement → decision → project → deliverable chain, and the two gaps no one finds alone — what was decided and no one builds, and the project whose record says it is doing another product
argument-hint: "[REQ-xxx o código de proyecto] o vacío para toda la cadena / [REQ-xxx or project code] or empty for the whole chain"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
model: sonnet
---

# /product-trace — La trazabilidad

> **Dónde está la configuración:** `.criterio/producto/<código>/config.json`, en la carpeta donde corre la sesión; con un solo producto configurado es ese, con varios el del código que viene en el argumento. La escribe `/criterio-product:product-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `producto.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF.


## Lo primero, antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Para qué existe

*«¿Qué falta para tener el producto completo?»* es una pregunta que hoy se responde
preguntándole a la gente. Con el registro y las fichas de los proyectos, **es un filtro.**

Y al hacerlo aparecen dos brechas que nadie encuentra por su cuenta:

1. **Lo que se decidió construir y nadie está construyendo.** Se decidió en un comité, se
   escribió en el acta, y no entró en el alcance de ningún proyecto. Se descubre meses
   después, normalmente en otro comité.
2. **El proyecto que dice ejecutar tu producto, y cuya ficha dice que ejecuta otro.**
   **Alba no le cree a su propio registro:** lo confirma contra la ficha del proyecto, que
   tiene otro dueño y otra cadencia.

## Invocación

```
/product-trace                  toda la cadena, con las dos brechas
/product-trace REQ-014          un requerimiento, hasta su entregable
/product-trace PRY-101          qué de tu producto está en ese proyecto
```

## Flujo

**1. Recalcula, y pásale las fichas.** Sin la carpeta de fichas **ninguna traza se da por
confirmada**, y eso sale dicho en la salida: es mejor que dar por bueno lo que no se verificó.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" compute --state <estado> --config <archivo> --fichas <fichas>
```

Las fichas son las de los proyectos que ejecutan el producto. Pueden venir de la PMO, o de
lo que cada gerente publique con `/pm-publish` en la carpeta de gobierno de su proyecto.
**Si no tienes acceso a ninguna, dilo y sigue**: la cadena hasta la decisión se puede armar
igual, y la parte que falta queda declarada.

**2. Arma la cadena, requerimiento por requerimiento.** Aplica **requirement-record**:

```
REQ-014 → decisión del comité del 8-oct → PRY-101 → [entregables]
```

Cada eslabón con su cita. Un eslabón sin cita rompe la cadena, y se dice dónde se rompió.

**3. Confirma cada traza contra la ficha.** El cálculo emite `trace_not_confirmed` con el
motivo, y hay tres motivos distintos que no se mezclan:

| Motivo | Qué significa |
|---|---|
| No hay ficha de ese proyecto | No se puede confirmar. Puede ser que el proyecto exista y su ficha no esté publicada |
| La ficha no dice qué producto ejecuta | El campo está vacío en el otro lado. **Es un hallazgo del otro lado**, y se dice así |
| La ficha dice otro producto | El desacuerdo real. Uno de los dos registros está mirando mal, y hay que ir a ver |

**4. Lee la cobertura del producto, y no la infles.** De lo decidido, cuánto tiene proyecto,
cuánto tiene entregable con evidencia, cuánto está entregado. **Lo que está entregado no
necesita traza** — es historia, no hallazgo.

**5. Y la vuelta: qué está construyendo un proyecto que tu registro no tiene.** Si una ficha
dice que ejecuta tu producto y ninguno de tus requerimientos la nombra, **alguien está
construyendo algo que no está en el registro.** Es la brecha en la otra dirección, y es la
que hace que el registro sirva como inventario y no solo como intención.

## Salida

```markdown
## Trazabilidad — [producto] · al [fecha]
[N] decididos · [N] con proyecto · [N] confirmados contra la ficha · [N] entregados

### Decidido y nadie lo está construyendo
| REQ | Título | Decidido el | Por quién |
[Va primero.]

### La traza no se confirma
| REQ | Dice ejecutarlo | La ficha dice | Motivo |

### Lo que un proyecto construye y el registro no tiene
| Proyecto | Su ficha dice que ejecuta este producto | Ningún REQ lo nombra |

### La cadena completa
| REQ | Estado | Decisión | Proyecto | Confirmado | Entregables |

### Sin fichas a la vista
[Qué proyectos no se pudieron confirmar y por qué. Si hay todas, se omite.]
```

**Si todo lo decidido tiene proyecto y toda traza está confirmada, una línea:** *«[N]
requerimientos decididos, todos con proyecto y todos confirmados contra su ficha.»* Y se
acaba.

## Lo que este comando no hace

- **No escribe en la ficha del proyecto.** Es de otro dueño. Cuando los dos no coinciden, el
  desacuerdo se reporta; no se arregla desde aquí. **Es la misma regla que gobierna a las dos
  fichas del proyecto, un nivel más arriba.**
- **No le pide nada a ningún gerente de proyecto.** Produce la lista; pedir que publiquen su
  ficha es una conversación.
- **No decide quién tiene razón** cuando el registro y la ficha difieren. Dice qué dice cada
  uno, con su documento y su fecha, y la mitad de las veces el que tiene razón es el otro.
- **No cuenta avance.** Cuántos entregables hay no es cuánto avanzó el producto, y confundir
  las dos cosas es el informe que a nadie le sirve.

## Después

Si hay decididos sin proyecto, ofrece `/product-charter` para el que ya esté listo para
serlo. Si hay trazas que no se confirman, la salida es una conversación con ese gerente de
proyecto, y conviene decirlo así en vez de proponer un comando.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida --state <estado> --what product-trace \
    --salida <estado>/corridas/salida-product-trace.md \
    --caso <código del producto, el de la configuración> \
    --nota "qué se decidió y nadie está construyendo"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` cuenta lo que hay que contar y deja `<estado>/corridas/<fecha>-product-trace-<n>.md`: qué encontró por señal, cuánto tardó, y cuántos hallazgos más o menos que la vez anterior.
