---
description: The reconciliation of each bank account for the period, with its open items by age and the unexplained difference
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /bank-reconcile — Bank reconciliation

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Each folder in `20-bancos/` is an account: the bank statement against the book subledger. Apply **reconciliation**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what bank-reconcile
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-bank-reconcile.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

The engine does the matching in three passes —exact reference, amount and date within the window, amount alone if it is unique— and classifies what stays open: deposits in transit, outstanding checks, unrecorded credit and debit notes. **The unexplained difference must be zero**; if it is not, the report shows it as a signal.

If the engine says a file is missing columns, ask the person what they are called in their export and record it in `columns` in the configuration; do not guess a column's value.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-bank-reconcile.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what bank-reconcile \
    --salida <estado>/corridas/salida-bank-reconcile.md \
    --caso <YYYY-MM> \
    --nota "cuentas conciliadas, partidas abiertas, diferencias sin explicar"
```
