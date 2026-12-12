---
description: Los usos de IA sin dueño, y los que procesan datos personales sin base legal o sin evaluación de impacto / AI uses without an owner, and those processing personal data without a legal basis or an impact assessment
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /ai-use-check — Los usos de inteligencia artificial

> **Dónde está la configuración:** `.criterio/gobierno/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-data-governance:governance-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `datos.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No asignas un dueño, no decides una clasificación y no borras nada.** Dices qué conjunto no tiene dueño ni clasificación, qué política se venció, qué dato pasó su plazo y qué término no está en el glosario; la decisión es del área de datos y del dueño de cada dato. **Nunca te conectas a una base ni procesas un dato personal**: procesas exportaciones, y de una base con datos personales solo sus metadatos.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-data-governance:governance-setup`, que registra la aceptación: este comando no produce nada sin ella.

El registro de usos de IA de `50-ia/`: el sistema, los datos, la base legal, la evaluación de impacto y el dueño de cada uso. Aplica **ai-use-register**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" reporte --config <config> --period <AAAA-MM> --what ai-use-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

No decidas si un uso es aceptable ni qué base legal le corresponde.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-ai-use-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" corrida --config <config> --what ai-use-check \
    --salida <estado>/corridas/salida-ai-use-check.md \
    --caso <AAAA-MM> \
    --nota "usos de IA sin dueño, sin base legal o sin evaluación de impacto"
```
