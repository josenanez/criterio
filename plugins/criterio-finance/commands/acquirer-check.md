---
description: Card and payment-gateway sales against the acquirer's settlement: what was not settled, the net that does not tie and the fee above the agreed rate
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /acquirer-check — Acquirer settlements

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Each folder in `70-operaciones/adquirentes/` is an acquirer or a gateway: its sales against its settlement, and the agreed rate in `00-referencia/tarifas-adquirentes`. Apply **acquirer-settlement**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what acquirer-check
```

**The engine writes the report**, in the common format, and it stays in `<estado>/cierre/<YYYY-MM>/reporte-acquirer-check.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

If an acquirer has no rate in the reference, say so and ask the person for the contract or the rate; do not assume it.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-acquirer-check.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what acquirer-check \
    --salida <estado>/corridas/salida-acquirer-check.md \
    --caso <YYYY-MM> \
    --nota "acquirers checked, unsettled batches, mismatched nets, fees above the rate"
```
