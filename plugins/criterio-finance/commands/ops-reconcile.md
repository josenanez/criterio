---
description: Las interfaces del core contra lo contabilizado, lote por lote, y las cuentas puente y por aplicar con su antigüedad y su responsable / The core system's interfaces against what was booked, batch by batch, and the suspense and unapplied accounts with their age and their owner
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /ops-reconcile — Conciliación operativa

> **Dónde está la configuración:** `.criterio/finanzas/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la del NIT o RUC que viene en el argumento. La escribe `/criterio-finance:finance-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras las calcula el código.** Toda cifra que muestres —saldo, diferencia, porcentaje, días, conteo— se copia de la salida de `finanzas.py`, con todos sus dígitos. Si el motor no la da, no se escribe: se dice qué dato falta para calcularla.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-finance:finance-setup`, que registra la aceptación: este comando no produce nada sin ella.

Cada carpeta de `70-operaciones/interfaces/` es una interfaz: lo que el core procesó contra lo contabilizado. Las cuentas puente son las de `accounts.suspense` de la configuración, con su auxiliar en `10-contabilidad/auxiliares/`. Aplica **operational-reconciliation** y **suspense-accounts**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what ops-reconcile
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/cierre/<AAAA-MM>/reporte-ops-reconcile.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Si `accounts.suspense` está vacía, pregunta a la persona qué cuentas son puente, transitorias o por aplicar: propón las que el balance o un auxiliar nombran así y regístralas en la configuración solo con su confirmación. Si el motor dice que faltan columnas, pregunta cómo se llaman en su exportación y regístralo en `columns`.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-ops-reconcile.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what ops-reconcile \
    --salida <estado>/corridas/salida-ops-reconcile.md \
    --caso <AAAA-MM> \
    --nota "interfaces cruzadas, lotes con diferencia, partidas puente por antigüedad"
```
