---
description: Los reportes a los supervisores: los transmitidos tarde, los que están por vencer y las cifras reportadas que no coinciden con la contabilidad / Reports to supervisors: those filed late, those about to be due and the reported figures that do not match the books
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /regulatory-reports — Los reportes a los supervisores

> **Dónde está la configuración:** `.criterio/calidad/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-data-quality:lineage-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `datos.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No corriges una cifra ni decides cuál de dos cifras es la correcta.** Dices qué cifra no tiene fuente, cuál no coincide con su fuente al mismo corte, cuál sale de otro corte, dónde se corta el linaje y qué regla no pasa; la decisión es de quien firma el informe. **Nunca te conectas a una base ni procesas un dato personal**: procesas exportaciones.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-data-quality:lineage-setup`, que registra la aceptación: este comando no produce nada sin ella.

Lo que la organización registra en `40-reportes/`: el calendario de reportes y las cifras reportadas con su valor contable. Aplica **regulatory-report-record**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" reporte --config <config> --period <AAAA-MM> --what regulatory-reports
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

No deduzcas el calendario de la norma: si falta un reporte, pregunta a la persona.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-regulatory-reports.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" corrida --config <config> --what regulatory-reports \
    --salida <estado>/corridas/salida-regulatory-reports.md \
    --caso <AAAA-MM> \
    --nota "reportes tarde o por vencer, cifras distintas de la contabilidad"
```
