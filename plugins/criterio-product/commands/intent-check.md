---
description: La cadena de cada requerimiento según el AI-Native SDLC Playbook: intent.md, spec.md y plan.md, con la especificación sin intención, la intención que cambió después y lo que se construye sin plan / Each requirement's chain under the AI-Native SDLC Playbook: intent.md, spec.md and plan.md, with the spec without intent, the intent that changed afterwards and what is built without a plan
argument-hint: "[REQ-xxx] o vacío para todo el registro / [REQ-xxx] or empty for the whole register"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
---

# /intent-check — La cadena de intención, especificación y plan

> **Dónde está la configuración:** `.criterio/producto/<código>/config.json`, en la carpeta donde corre la sesión; con un solo producto configurado es ese, con varios el del código que viene en el argumento. La escribe `/criterio-product:product-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `producto.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF.


## Lo primero, antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Para qué existe

El AI-Native SDLC Playbook de Anthropic propone que cada etapa deje un archivo en git y que la siguiente parta de él: `intent.md` (la idea en palabras de quien la tuvo), `spec.md` (requisitos y diseño) y `plan.md` (qué archivos cambian, en qué orden y con qué pruebas). Este comando mira esa cadena en cada requerimiento.

## Flujo

Aplica **intent-record**: en la ficha de cada requerimiento, `artifacts` con la ruta y la fecha de su intent.md, su spec.md y su plan.md, cada uno con su cita. Lo que no existe no se escribe.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" compute --state <estado> --config <archivo> --fichas <fichas>
```

Toda fecha y todo conteo se copia de esa salida. Las señales: `spec_without_intent`, `intent_changed_after_spec` y `build_without_plan`.

**Sin juicio sobre el contenido.** No digas si una especificación es buena ni redactes un plan: muestra la cadena y quién la completa.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/producto.py" corrida --state <estado> --what intent-check \
    --salida <estado>/corridas/salida-intent-check.md \
    --caso <código del producto, el de la configuración> \
    --nota "requerimientos con la cadena intent, spec y plan incompleta o desordenada"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` cuenta lo que hay que contar y deja `<estado>/corridas/<fecha>-intent-check-<n>.md`: qué encontró por señal, cuánto tardó, y cuántos hallazgos más o menos que la vez anterior.
