---
description: Las ventas con tarjeta y por pasarela contra la liquidación del adquirente: lo que no se liquidó, el neto que no cuadra y la comisión sobre la tarifa pactada
argument-hint: "[AAAA-MM] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /acquirer-check — Liquidaciones de adquirentes

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Cada carpeta de `70-operaciones/adquirentes/` es un adquirente o una pasarela: sus ventas contra su liquidación, y la tarifa pactada en `00-referencia/tarifas-adquirentes`. Aplica **acquirer-settlement**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what acquirer-check
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/cierre/<AAAA-MM>/reporte-acquirer-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Si un adquirente no tiene tarifa en la referencia, dilo y pide el contrato o la tarifa a la persona; no la supongas.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-acquirer-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what acquirer-check \
    --salida <estado>/corridas/salida-acquirer-check.md \
    --caso <AAAA-MM> \
    --nota "adquirentes revisados, lotes sin liquidar, netos distintos, comisiones sobre la tarifa"
```
