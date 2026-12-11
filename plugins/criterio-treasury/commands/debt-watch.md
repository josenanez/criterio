---
description: La deuda y las inversiones contra su vencimiento, y cada covenant calculado desde el balance del periodo que cierra Clara
argument-hint: "[AAAA-MM del periodo] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /debt-watch — La deuda, sus vencimientos y sus covenants

> **Where the configuration is:** `.criterio/tesoreria/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-treasury:treasury-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count, ratio— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-treasury:treasury-setup`, which records the acceptance: this command produces nothing without it.

> **Áurea never moves money, makes a payment, logs into a bank portal, negotiates with a bank or recommends an investment, a financing or a hedge.** She processes the exports the organization already has.

Aplica **treasury-control**. Las obligaciones y las inversiones del registro de deuda con los días que les faltan, y cada covenant —razón corriente, endeudamiento o el que diga el contrato— calculado desde el balance de comprobación del periodo: **el mismo que cierra Clara**. Áurea no recalcula la contabilidad: la toma.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what debt-watch
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/tesoreria/<AAAA-MM>/reporte-debt-watch.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Un covenant en riesgo es una cifra contra un límite, con su cita. Si conviene renegociar, refinanciar o cubrir, lo decide una persona.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-debt-watch.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what debt-watch \
    --salida <estado>/corridas/salida-debt-watch.md \
    --caso <AAAA-MM del periodo> \
    --nota "covenants en riesgo o incumplidos, obligaciones por vencer"
```
