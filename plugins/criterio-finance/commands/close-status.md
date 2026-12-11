---
description: The status of the close: what was declared against what is evidenced, task by task in the checklist, with the critical path
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /close-status — The status of the close

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

It matches each checklist task with its evidence in `40-soportes/`, its date and its dependencies, and puts next to it the status someone declared. **The difference between the two is the finding.** Apply **close-checklist** to process the checklist and **close-record** for what was declared.

## Flow

**1.** If a statement about the status of the close arrived since the last run —«September is closed»—, record it in `declared` in the record with its citation and its date.

**2.** Calculate and show:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what close-status
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-close-status.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

**A task is done when a support proves it.** The checklist marking it done does not close it: it stays as *done without evidence*. The evidence is a file in `40-soportes/` whose name starts with the task id.

## What Clara does not do

She does not declare the status of the close: the controller does. Clara shows against what.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-close-status.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what close-status \
    --salida <estado>/corridas/salida-close-status.md \
    --caso <YYYY-MM> \
    --nota "tasks with evidence over the total, open signals"
```
