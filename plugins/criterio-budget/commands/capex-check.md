---
description: The capital projects that spent more than approved and the ones spending without approval
argument-hint: "[YYYY-MM of the cutoff] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /capex-check — Capital spending

> **Where the configuration is:** `.criterio/presupuesto/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-budget:budget-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-budget:budget-setup`, which records the acceptance: this command produces nothing without it.

The year's capital spending in `presupuesto-<YYYY>/50-inversion/`: what was approved, what was spent and the minutes for each additional amount. Apply **capex-record**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --year <YYYY> --period <YYYY-MM> --what capex-check
```

**The engine writes the report**, in the common format. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

Do not decide whether a project continues or is extended: show the difference and its minutes.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-capex-check.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what capex-check \
    --salida <estado>/corridas/salida-capex-check.md \
    --caso <YYYY-MM of the cutoff> \
    --nota "capital spending above approval or without approval"
```
