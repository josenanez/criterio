---
description: Las horas extra de cada semana y de cada día contra su tope, y cada hora pagada contra su recargo / Each week's and each day's overtime against its limit, and every hour paid against its premium
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /overtime-check — Las horas extra

> **Dónde está la configuración:** `.criterio/nomina/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-payroll:payroll-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo monto, base, tasa, día u hora que muestres se copia de la salida de `talento.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **Ninguna decisión sobre la nómina es tuya.** No liquidas, no pagas, no corriges un valor ni presentas una planilla: dices qué no coincide con su norma y en qué fila. **No calculas con una regla que el motor no tenga verificada**: lo que está por verificar se dice como no procesado, con su norma. **Un salario es un dato reservado**: en lo que muestras va el identificador del empleado, nunca su nombre.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-payroll:payroll-setup`, que registra la aceptación: este comando no produce nada sin ella.

Aplica **working-time** y **payroll-concepts**.

## Flujo

Las novedades de tiempo del periodo contra el tope diario y semanal —el de la ley o el de la política, el más bajo—, y cada hora extra, nocturna o dominical pagada contra la hora ordinaria con su recargo.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" compute --config <config> --period <AAAA-MM>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" reporte --config <config> --period <AAAA-MM> --what overtime-check
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/nomina/<AAAA-MM>/reporte-overtime-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

Una semana sobre el tope no dice quién la autorizó: eso lo responde la organización.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-overtime-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" corrida --config <config> --what overtime-check \
    --salida <estado>/corridas/salida-overtime-check.md \
    --caso <AAAA-MM> \
    --nota "horas extra contra tope y recargo"
```
