---
description: Los requerimientos del supervisor vencidos sin respuesta y los respondidos tarde / Supervisor requests overdue without an answer and those answered late
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /supervisor-check — Los requerimientos del supervisor

> **Dónde está la configuración:** `.criterio/seguimiento/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-remediation:remediation-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/auditoria.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día o conteo que muestres se copia de la salida de `auditoria.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No cierras un hallazgo, no validas una evidencia por tu cuenta, no aceptas un riesgo y no comunicas nada al comité.** Dices qué plan venció sin evidencia, qué cierre no tiene con qué sostenerse, qué hallazgo vuelve y qué riesgo aceptado no llegó a quien debía llegar; lo que se concluye es del responsable de auditoría. **Las Normas Globales de Auditoría Interna se citan por su número y su título**, nunca por su texto.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/auditoria.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-remediation:remediation-setup`, que registra la aceptación: este comando no produce nada sin ella.

Los requerimientos de `30-seguimiento/requerimientos`: cada uno con su plazo y su respuesta. Aplica **regulator-requests**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/auditoria.py" reporte --config <config> --period <AAAA-MM> --what supervisor-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

No redactes la respuesta al supervisor ni pidas una prórroga.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-supervisor-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/auditoria.py" corrida --config <config> --what supervisor-check \
    --salida <estado>/corridas/salida-supervisor-check.md \
    --caso <AAAA-MM> \
    --nota "requerimientos del supervisor vencidos o respondidos tarde"
```
