---
description: La conciliación de cada cuenta bancaria del periodo, con sus partidas abiertas por antigüedad y la diferencia sin explicar
argument-hint: "[AAAA-MM] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /bank-reconcile — Conciliación bancaria

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Cada carpeta de `20-bancos/` es una cuenta: el extracto contra el auxiliar de libros. Aplica **reconciliation**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what bank-reconcile
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/cierre/<AAAA-MM>/reporte-bank-reconcile.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

El cruce lo hace el motor en tres pasadas —referencia exacta, valor y fecha dentro de la ventana, valor solo si es único— y clasifica lo que queda abierto: consignaciones en tránsito, cheques pendientes de cobro, notas crédito y débito sin registrar. **La diferencia sin explicar debe ser cero**; si no lo es, el reporte la muestra como señal.

Si el motor dice que faltan columnas en un archivo, pregunta a la persona cómo se llaman en su exportación y regístralo en `columns` de la configuración; no adivines el valor de una columna.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-bank-reconcile.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what bank-reconcile \
    --salida <estado>/corridas/salida-bank-reconcile.md \
    --caso <AAAA-MM> \
    --nota "cuentas conciliadas, partidas abiertas, diferencias sin explicar"
```
