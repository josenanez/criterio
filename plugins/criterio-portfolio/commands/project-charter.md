---
description: Revisa o redacta el acta de constitución de un proyecto, señalando qué falta y qué consecuencia tiene que falte / Reviews or drafts a project charter, pointing out what is missing and what that absence means
argument-hint: "<código del proyecto> [revisar|redactar] / <project code> [revisar|redactar]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
---

# /project-charter — Acta de constitución

> **Dónde está la configuración:** `.criterio/portafolio/config.json`, en la carpeta donde corre la sesión. La escribe `/criterio-portfolio:portfolio-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `portafolio.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF. Sin eso, responde preguntas pero no generes el acta.
> Abre declarando si hay acta previa y de cuándo. Cierra con el pie de rigor.

## Antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Invocación

```
/project-charter PRY-014 revisar
/project-charter PRY-020 redactar
```

## Modo revisar

Aplica **governance-artifacts** contra el acta que exista y reporta **qué falta y qué consecuencia tiene**. Un vacío sin consecuencia es una queja; con consecuencia es un hallazgo.

El campo que falta en nueve de cada diez actas es **la autoridad del gerente**: hasta qué monto y qué cambio de alcance puede decidir sin subir a comité. Su ausencia es la razón por la que todo termina en el comité, y así se reporta.

Los otros que hay que buscar explícitamente: objetivo de negocio en vez de descripción de la solución, exclusiones declaradas, patrocinador con nombre de persona, supuestos y restricciones, criterio de éxito medible y quién lo mide.

## Modo redactar

Solo con lo que sustenten los documentos y lo que el gerente confirme en la conversación. **Lo que no esté, se deja marcado como pendiente de definir, no se completa con lo razonable.** Un acta con campos inventados es peor que un acta incompleta: parece cerrada.

## Salida

```markdown
## Acta — [proyecto]
**Estado:** [existe, del (fecha) | no existe]

### Qué falta
| Campo | Estado | Consecuencia |

### Contenido
**Objetivo de negocio:** [medible, no la solución]
**Alcance:**
**Exclusiones:** [lo que el proyecto declara que NO hace]
**Patrocinador:** [persona] · **Gerente:** [persona]
**Autoridad del gerente:** hasta [monto] y [qué cambios] sin comité
**Comité al que reporta:** · **Cadencia:**
**Supuestos:** · **Restricciones:**
**Criterio de éxito:** [medible] · **Lo mide:** [quién]
**Hitos principales:**

[Cada campo con su fuente si viene de un documento, o marcado como pendiente.]
```

## Después

Si el acta quedó sin autoridad declarada, ofrece llevar esa definición al comité: es una decisión, no un trámite. Si de la revisión salieron supuestos, ofrece pasarlos al registro RAID.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida --state <estado> --what project-charter \
    --salida <estado>/corridas/salida-project-charter.md \
    --caso <código del proyecto> \
    --nota "qué produjo, y qué dijo que no sabía"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` deja `<estado>/corridas/<fecha>-project-charter.md`: cuánto tardó, sobre cuántos casos, qué señales estaban abiertas, y la nota.
