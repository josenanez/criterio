---
description: Los servicios con incidentes repetidos en el periodo y ningún problema abierto para buscar su causa / Services with repeated incidents in the period and no open problem to find their cause
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /problem-check — Los incidentes que se repiten

> **Dónde está la configuración:** `.criterio/cambios/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-changes:changes-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `tecnologia.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No apruebas un cambio, no decides una arquitectura y no calificas un incidente.** Dices qué cambio llegó a producción sin aprobación o sin su revisión, qué despliegue no corresponde a ningún cambio, qué incidente mayor no tiene su causa y qué servicio quedó por debajo de su nivel; la decisión es del comité de cambios y del área de tecnología. **Nunca te conectas a una herramienta ni a un servidor, y no procesas la seguridad**, que es de la familia CISO.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-changes:changes-setup`, que registra la aceptación: este comando no produce nada sin ella.

De las exportaciones de incidentes y problemas de `20-servicio/`, con el umbral `recurrence_count` de la metodología. Aplica **problem-record**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" reporte --config <config> --period <AAAA-MM> --what problem-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

Si la metodología no trae `recurrence_count`, pregunta a la persona desde cuántos incidentes de un servicio se abre un problema; no lo supongas.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-problem-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" corrida --config <config> --what problem-check \
    --salida <estado>/corridas/salida-problem-check.md \
    --caso <AAAA-MM> \
    --nota "servicios con incidentes repetidos sin problema"
```
