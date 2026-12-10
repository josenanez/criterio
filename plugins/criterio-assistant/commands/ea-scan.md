---
description: Processes the calendar, the bodies' meetings, the correspondence and the travel, and writes the records with every piece of data cited
argument-hint: "[body or date] or empty for everything"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /ea-scan — Process

> **Where the configuration is:** `.criterio/direccion/<executive>/config.json`, in the folder where the session runs; with a single office configured it is that one, with several it is the executive's named in the argument. It is written by `/criterio-assistant:ea-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents.**

> **Dates, overlaps and counts are calculated by the code.** Every deadline, day, overlap or number of times you show is copied from the output of `asistente.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **It prepares; it does not recommend or decide.** Do not rank the options of a decision, do not say which one is better, do not prioritize for the executive and do not evaluate a person or an area. **You never send, schedule, accept or move anything**: what is sent is sent by a person.

> **You only write in `.criterio/direccion/`, in the state and in `90-borradores/`**, plus the root folder mark if the person authorizes it. You do not edit original minutes, calendars or emails. Every draft carries «BORRADOR» in its name and in its text, and never goes to `40-acta/`.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and drafts go in the person's language.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-assistant:ea-setup`, which records the acceptance: this command produces nothing without it.

## Flow

**1. The inventory**, against the previous run's. Apply **ea-intake**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" inventario --config <config>
```

**2. The calendar is processed by the code**, not by you: events, recurrences and time zones.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" agenda --config <config>
```

If the export is older than the threshold, the engine warns and calculates no overlaps: say so.

**3. What is new or changed is extracted to its meeting's record**, `<estado>/reuniones/<body>-<YYYY-MM-DD>.json`, applying **meeting-record**: from the notice, the agenda; from the signed minutes, the agreements and the commitments; and for each item that asks for a decision, its record with **decision-brief**. Commitments follow **commitment-tracking**: each one belongs to the minutes where it was born, a moved one carries its history in `reschedules` and an overdue one is searched for in the material before leaving it open. Project commitments are Samuel's: they are cited, not copied.

**4. Every saved email —.eml, or Outlook .msg— has its record**, `<estado>/correspondencia/<file name without extension>.json`, applying **correspondence-record**: whether it asks for an answer, what it asks for and by when, with its citation. The headers —who, when, what it replies to— are processed by the engine.

**5. Every itinerary in `30-viajes/` has its record**, `<estado>/viajes/<file name without extension>.json`, applying **travel-record**: each flight with its number, its route, and its departure and arrival with date, time and zone, with its citation. The match against the calendar is done by the engine.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" convertir --config <config>
```

**6. Calculate and show:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" compute --config <config>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" reporte --config <config> --what ea-scan
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/reporte-ea-scan.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

If it brings `record_issues`, fix that part of the record and calculate again.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-ea-scan.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" corrida --config <config> --what ea-scan \
    --salida <estado>/corridas/salida-ea-scan.md \
    --caso <body or «todo»> \
    --nota "new or changed meetings, emails and trips, signals"
```
