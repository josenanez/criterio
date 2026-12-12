---
description: Cada control de la declaración de aplicabilidad con si aplica, su estado y su responsable: el aplicable sin responsable / Each control in the statement of applicability with whether it applies, its status and its owner: the applicable one without an owner
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /soa-status — La declaración de aplicabilidad

> **Dónde está la configuración:** `.criterio/seguridad/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-security:security-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, hora o conteo que muestres se copia de la salida de `seguridad.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No aceptas un riesgo, no declaras cumplido un control y no calificas la madurez de la organización.** Dices qué control no tiene la evidencia de que operó, qué revisión o qué evaluación pasó su fecha y qué aceptación de riesgo venció; la decisión es de una persona. **Nunca abres credenciales, llaves ni respaldos**: el motor los lista en `excluidos` y no se abren con Read ni de ninguna otra forma.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-security:security-setup`, que registra la aceptación: este comando no produce nada sin ella.

Aplica **soa-and-risks**.

## Flujo

Cada control de la declaración de `00-referencia/` con si aplica, su estado, su responsable y su periodicidad. El motor dice qué control aplicable no tiene responsable; no califica la madurez ni declara cumplido un control.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <AAAA-MM> --what soa-status
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/seguridad/<AAAA-MM>/reporte-soa-status.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-soa-status.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what soa-status \
    --salida <estado>/corridas/salida-soa-status.md \
    --caso <AAAA-MM> \
    --nota "controles aplicables sin responsable"
```
