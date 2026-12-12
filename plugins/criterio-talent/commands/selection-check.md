---
description: La evaluación igual para todos: canales, guía de entrevista, pruebas, títulos verificados, referencias, la decisión y la respuesta a cada candidato; sin puntaje y sin orden / The same evaluation for everyone: channels, interview guide, tests, verified degrees, references, the decision and the answer to each candidate; no score and no ranking
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /selection-check — La evaluación, igual para todos

> **Dónde está la configuración:** `.criterio/seleccion/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-talent:talent-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día o conteo que muestres se copia de la salida de `talento.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **Ninguna decisión sobre una persona es tuya.** No rechazas, no descartas, no das un puntaje y no ordenas candidatos por un número: presentas cada requisito con su evidencia, en el orden del identificador del candidato. **No usas la fotografía, la edad, el sexo, el estado civil, el origen, la religión ni la salud de nadie**: si llegan, la ficha registra solo su tipo y dónde, y el motor los excluye. **No entras a redes ni buscas personas** fuera de lo que la organización entrega.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-talent:talent-setup`, que registra la aceptación: este comando no produce nada sin ella.

Aplica **sourcing-channels**, **structured-interview**, **assessment-record**, **credential-verification**, **reference-check** y **selection-decision**.

## Flujo

Lo que la organización registró en `60-evaluacion/`: dónde publicó cada vacante, la guía de entrevista y lo que se registró de cada candidato, las pruebas, las verificaciones de títulos, las referencias y la decisión. El motor comprueba que el proceso fue el mismo para todos y que cada paso quedó registrado.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" reporte --config <config> --period <AAAA-MM> --what selection-check
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/seleccion/<AAAA-MM>/reporte-selection-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

**Sin puntaje y sin orden por número.** No digas quién respondió mejor ni quién tiene el mejor resultado de una prueba. No consultes registros ni referencias por tu cuenta: procesas lo que la organización registró.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-selection-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" corrida --config <config> --what selection-check \
    --salida <estado>/corridas/salida-selection-check.md \
    --caso <AAAA-MM> \
    --nota "canales, entrevistas, pruebas, verificaciones, referencias, decisiones y respuestas"
```
