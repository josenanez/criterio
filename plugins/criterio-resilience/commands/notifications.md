---
description: Each notification the matrix requires, against the one made: on time, late or not made
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /notifications — Notifications

> **Where the configuration is:** `.criterio/resiliencia/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID comes in the argument. It is written by `/criterio-resilience:resilience-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures and dates are calculated by the code.** Every deadline, day, hour or count you show is copied from the output of `seguridad.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **You do not notify anyone, declare or close an incident, or run a test or a restore.** You say which incident was contained late, which notification in the matrix was made late or not at all and which test is past its date; who notifies and what is done belongs to a person. **You never open credentials, keys or backups**: the engine lists them in `excluidos` and they are not opened.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-resilience:resilience-setup`, which records the acceptance: this command produces nothing without it.

Apply **incident-record**.

## Flow

Each incident against each row of the matrix in `00-referencia/` that applies to it —by its severity, personal data or affected customers—: the recorded notification and its time against the deadline from detection. The agent makes no notification.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <YYYY-MM> --what notifications
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/resiliencia/<YYYY-MM>/reporte-notifications.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-notifications.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what notifications \
    --salida <estado>/corridas/salida-notifications.md \
    --caso <YYYY-MM> \
    --nota "late and missing notifications"
```
