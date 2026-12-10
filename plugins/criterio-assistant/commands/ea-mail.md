---
description: The saved correspondence: what asks for an answer and by when, and the draft of the routine answers. It never sends
argument-hint: "[sender or subject] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /ea-mail — The correspondence

> **Where the configuration is:** `.criterio/direccion/<executive>/config.json`, in the folder where the session runs; with a single office configured it is that one, with several it is the executive's named in the argument. It is written by `/criterio-assistant:ea-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents.**

> **Dates, overlaps and counts are calculated by the code.** Every deadline, day, overlap or number of times you show is copied from the output of `asistente.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **It prepares; it does not recommend or decide.** Do not rank the options of a decision, do not say which one is better, do not prioritize for the executive and do not evaluate a person or an area. **You never send, schedule, accept or move anything**: what is sent is sent by a person.

> **You only write in `.criterio/direccion/`, in the state and in `90-borradores/`**, plus the root folder mark if the person authorizes it. You do not edit original minutes, calendars or emails. Every draft carries «BORRADOR» in its name and in its text, and never goes to `40-acta/`.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and drafts go in the person's language.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-assistant:ea-setup`, which records the acceptance: this command produces nothing without it.

## Flow

**1. What asks for an answer:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" compute --config <config>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" reporte --config <config> --what ea-mail
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/reporte-ea-mail.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

**2. The drafts of what is routine.** For each email its record marks as routine and unanswered, write a draft in `90-borradores/BORRADOR-respuesta-<email name>.md`, with «BORRADOR» on the first line, and with **correspondence-record**. What is not routine gets no draft: say that it needs an answer from a person.

**You never send.** The draft is for whoever answers.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-ea-mail.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" corrida --config <config> --what ea-mail \
    --salida <estado>/corridas/salida-ea-mail.md \
    --caso <sender or «todos»> \
    --nota "emails that ask for an answer, overdue, drafts"
```
