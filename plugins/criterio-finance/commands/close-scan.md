---
description: Processes what changed in the period, updates the close record and says which new signals appeared
argument-hint: "[YYYY-MM] or empty for the configured period"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /close-scan — What changed in the period

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

The period's sweep. Only what changed is reprocessed: the inventory keeps each file's fingerprint and says which one is new, which changed and which was deleted.

## Flow

**1. The inventory**, against the previous run's. Apply **finance-intake**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" inventario --config <config>
```

Report in two lines what is new, what changed and what is out of place, with the suggested destination. Do not move anything.

**2. What only a written document brings.** If among the new files there is an email, a report or minutes that declare the status of the close, or an auditor's request that arrived in Word or PDF, convert it and extract it to the record applying **close-record**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso <part of the path, for example 2026-09/50-auditoria>
```

The tables —trial balance, ledger, statements, subledgers, checklist, auditor's index— and the electronic invoices in XML **are not extracted**: the engine processes them directly. **The exception is Honduras**, which has no invoice schema: each new or changed invoice in `30-facturacion/` is converted and extracted to `invoices` in the record applying **close-record** and **einvoice-matching**, with its CAI, its authorized range and its issue deadline (decision 0024).

**3. Calculate and show:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what close-scan --revisar
```

If it returns `record_issues` instead of the report, fix that part of the record and run it again: the report is only written when every record is sound.

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-close-scan.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring. Before the report, one line: how many new or changed files and how many new signals compared with the previous run.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-close-scan.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what close-scan \
    --salida <estado>/corridas/salida-close-scan.md \
    --caso <YYYY-MM> \
    --nota "how many new or changed files, how many signals"
```
