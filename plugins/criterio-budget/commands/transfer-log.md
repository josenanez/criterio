---
description: Each budget transfer, addition or reduction with the minutes that approve it, and the ones that have none
argument-hint: "[YYYY-MM of the cutoff] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /transfer-log — Transfers and minutes

> **Where the configuration is:** `.criterio/presupuesto/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-budget:budget-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-budget:budget-setup`, which records the acceptance: this command produces nothing without it.

Apply **transfer-control**. The engine compares each version in `10-aprobado/` with the previous one, line by line, and matches each change with the minutes that approve it.

## Flow

**1.** If there are new minutes in `40-actas/`, convert them and record their movements in `minutes` in the record applying **budget-record**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso presupuesto-<YYYY>/40-actas
```

**2.** Calculate and show:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --year <YYYY> --period <YYYY-MM> --what transfer-log
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/presupuesto/<YYYY>/reporte-transfer-log.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

A transfer leaves the total unchanged; an addition or a reduction changes it, and the report shows them separately. Minutes whose movement does not appear in any version are listed as *minutes without an applied change*.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-transfer-log.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what transfer-log \
    --salida <estado>/corridas/salida-transfer-log.md \
    --caso <YYYY-MM of the cutoff> \
    --nota "changes, with and without minutes"
```
