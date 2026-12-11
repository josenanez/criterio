---
description: The budget committee material as a pack of decisions: each one with its figure, its citation and who takes it
argument-hint: "[YYYY-MM of the cutoff] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /budget-committee-pack — The committee material

> **Where the configuration is:** `.criterio/presupuesto/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-budget:budget-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-budget:budget-setup`, which records the acceptance: this command produces nothing without it.

Apply **committee-pack**. The decision points are the lines over the threshold, the forecasts above what was approved, the transfers without minutes and the previous committee's commitments with their evidence.

## Flow

**1.** From the previous committee's minutes in `40-actas/`, record its commitments in `committee_commitments` in the record applying **budget-record**, with their status and the evidence that proves it.

**2.** Calculate and show:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --year <YYYY> --period <YYYY-MM> --what budget-committee-pack
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/presupuesto/<YYYY>/reporte-budget-committee-pack.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

**The pack does not recommend the decision.** It presents each point with its figure and its citation, and leaves written who decides; the decision belongs to the committee.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-budget-committee-pack.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what budget-committee-pack \
    --salida <estado>/corridas/salida-budget-committee-pack.md \
    --caso <YYYY-MM of the cutoff> \
    --nota "decision points, previous committee commitments"
```
