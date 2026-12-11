---
description: The index of the auditor's pack: each request with its answer, its support and its status; it does not move or copy files
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /audit-pack — The auditor's pack

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Apply **audit-support**. The request index arrives as an auditor's table in `50-auditoria/requerimientos/`; the answers go in `50-auditoria/respuestas/`, with the request id at the start of the name.

## Flow

**1.** If a request arrived in Word, PDF or email and is not in the table, convert it and extract it to `audit_requests` in the record, applying **close-record**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso <YYYY-MM>/50-auditoria
```

**2.** Calculate and show:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what audit-pack
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-audit-pack.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

The index cites where each file is; it does not move or copy it.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-audit-pack.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what audit-pack \
    --salida <estado>/corridas/salida-audit-pack.md \
    --caso <YYYY-MM> \
    --nota "requests, answered with support, overdue"
```
