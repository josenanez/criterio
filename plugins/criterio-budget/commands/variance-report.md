---
description: Aprobado, ejecutado, comprometido, disponible y desviación por área y línea, contra la versión aprobada
argument-hint: "[AAAA-MM del corte] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /variance-report — Ejecución contra presupuesto

> **Where the configuration is:** `.criterio/presupuesto/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-budget:budget-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-budget:budget-setup`, which records the acceptance: this command produces nothing without it.

Aplica **variance-analysis**. Por área y línea: aprobado en el año, aprobado al corte —con la distribución mensual si la versión la trae; si no, el reporte lo dice—, ejecutado, comprometido, disponible y desviación.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --year <AAAA> --period <AAAA-MM> --what variance-report
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/presupuesto/<AAAA>/reporte-variance-report.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Si un área declaró que está dentro del presupuesto y los números no lo sostienen, el reporte lo muestra como señal: **la diferencia entre lo declarado y lo calculado es el hallazgo**. Tomás no declara el estado del presupuesto de nadie.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-variance-report.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what variance-report \
    --salida <estado>/corridas/salida-variance-report.md \
    --caso <AAAA-MM del corte> \
    --nota "líneas sobre el umbral, gasto sin línea"
```
