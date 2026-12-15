---
description: Cada salario contra el mínimo, cada aporte contra su tasa y su base, los pagos a quien ya se retiró y los pagos repetidos / Every salary against the minimum, every contribution against its rate and base, payments to leavers and repeated payments
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /payroll-check — La nómina contra la ley

> **Dónde está la configuración:** `.criterio/nomina/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-payroll:payroll-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo monto, base, tasa, día u hora que muestres se copia de la salida de `talento.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **Ninguna decisión sobre la nómina es tuya.** No liquidas, no pagas, no corriges un valor ni presentas una planilla: dices qué no coincide con su norma y en qué fila. **No calculas con una regla que el motor no tenga verificada**: lo que está por verificar se dice como no procesado, con su norma. **Un salario es un dato reservado**: en lo que muestras va el identificador del empleado, nunca su nombre.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-payroll:payroll-setup`, que registra la aceptación: este comando no produce nada sin ella.

Aplica **employee-master** y **payroll-concepts**.

## Flujo

Cada salario del maestro contra el mínimo del país, en proporción a la jornada pactada; cada aporte de la nómina contra su tasa sobre su base, con el piso y el tope que dice la norma; lo que se pagó a quien ya se había retirado o a quien no está en el maestro, y el mismo pago dos veces en el periodo.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" compute --config <config> --period <AAAA-MM>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" reporte --config <config> --period <AAAA-MM> --what payroll-check
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/nomina/<AAAA-MM>/reporte-payroll-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

Ningún pago se da por fraudulento ni por error: se dice cuál no coincide con su norma y por cuánto. Un concepto sin equivalencia no entra al cálculo y el reporte lo dice; la equivalencia la confirma la persona en el setup.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-payroll-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" corrida --config <config> --what payroll-check \
    --salida <estado>/corridas/salida-payroll-check.md \
    --caso <AAAA-MM> \
    --nota "salarios, aportes, pagos a retirados y repetidos"
```
