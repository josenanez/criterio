---
description: The draft minutes from the notes or the transcript, with every agreement and commitment cited, in 90-borradores
argument-hint: "[body and meeting date]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /ea-minutes — The draft minutes

> **Where the configuration is:** `.criterio/direccion/<executive>/config.json`, in the folder where the session runs; with a single office configured it is that one, with several it is the executive's named in the argument. It is written by `/criterio-assistant:ea-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents.**

> **Dates, overlaps and counts are calculated by the code.** Every deadline, day, overlap or number of times you show is copied from the output of `asistente.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **It prepares; it does not recommend or decide.** Do not rank the options of a decision, do not say which one is better, do not prioritize for the executive and do not evaluate a person or an area. **You never send, schedule, accept or move anything**: what is sent is sent by a person.

> **You only write in `.criterio/direccion/`, in the state and in `90-borradores/`**, plus the root folder mark if the person authorizes it. You do not edit original minutes, calendars or emails. Every draft carries «BORRADOR» in its name and in its text, and never goes to `40-acta/`.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and drafts go in the person's language.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-assistant:ea-setup`, which records the acceptance: this command produces nothing without it.

## Flow

**1. What is missing:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" compute --config <config>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" reporte --config <config> --what ea-minutes
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/reporte-ea-minutes.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

**2. The draft.** For the meeting the person asks for, process `30-notas/` and write the draft with **minutes-draft** in `90-borradores/BORRADOR-acta-<body>-<YYYY-MM-DD>.md`, with «BORRADOR» also on the first line of the text. Every agreement and every commitment, with its citation to the note; **one without an owner or a date is marked as such**, not filled in.

**Never put it in `40-acta/`.** The minutes are what gets signed; the draft is material for whoever writes them.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-ea-minutes.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" corrida --config <config> --what ea-minutes \
    --salida <estado>/corridas/salida-ea-minutes.md \
    --caso <body and date> \
    --nota "draft written, agreements without owner or date"
```
