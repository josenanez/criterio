---
description: The core system's interfaces against what was booked, batch by batch, and the suspense and unapplied accounts with their age and their owner
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /ops-reconcile — Operational reconciliation

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Each folder in `70-operaciones/interfaces/` is an interface: what the core processed against what was booked. The suspense accounts are those in `accounts.suspense` in the configuration, with their subledger in `10-contabilidad/auxiliares/`. Apply **operational-reconciliation** and **suspense-accounts**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what ops-reconcile
```

**The engine writes the report**, in the common format, and it stays in `<estado>/cierre/<YYYY-MM>/reporte-ops-reconcile.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

If `accounts.suspense` is empty, ask the person which accounts are suspense, transitory or unapplied: propose the ones the trial balance or a subledger names that way and record them in the configuration only with their confirmation. If the engine says columns are missing, ask what they are called in their export and record it in `columns`.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-ops-reconcile.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what ops-reconcile \
    --salida <estado>/corridas/salida-ops-reconcile.md \
    --caso <YYYY-MM> \
    --nota "interfaces matched, batches with a difference, suspense items by age"
```
