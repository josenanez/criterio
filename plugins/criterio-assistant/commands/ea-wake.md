---
description: What is due today in the office — meetings in the window, pending minutes, correspondence deadlines — and if nothing is due, it stays quiet
argument-hint: "[YYYY-MM-DD to simulate another day]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /ea-wake — What is due today

> **First, before everything else —before looking for the configuration and the terms—, a single call:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" despertar --what ea-wake --registrar`
> It asks every configuration of this agent in the folder. **If `callado` is true, the engine already recorded the run: show its `linea` and stop there**, with no other call. If not, go on with what follows for each entity in `entidades` that is not quiet; if one brings `terminos_vigentes` false, apply the terms rule first.

> **Where the configuration is:** `.criterio/direccion/<executive>/config.json`, in the folder where the session runs; with a single office configured it is that one, with several it is the executive's named in the argument. It is written by `/criterio-assistant:ea-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents.**

> **Dates, overlaps and counts are calculated by the code.** Every deadline, day, overlap or number of times you show is copied from the output of `asistente.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **It prepares; it does not recommend or decide.** Do not rank the options of a decision, do not say which one is better, do not prioritize for the executive and do not evaluate a person or an area. **You never send, schedule, accept or move anything**: what is sent is sent by a person.

> **You only write in `.criterio/direccion/`, in the state and in `90-borradores/`**, plus the root folder mark if the person authorizes it. You do not edit original minutes, calendars or emails. Every draft carries «BORRADOR» in its name and in its text, and never goes to `40-acta/`.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and drafts go in the person's language.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-assistant:ea-setup`, which records the acceptance: this command produces nothing without it.

> This is the command the clock invokes, not the person. It may run with nobody watching.

**If nothing is due, it produces nothing.**

## Flow

**1. Ask what is due:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" despertar --config <config>
```

**2. If `callado` is true, stop here** —with an open request it never is—, in one line.

**Requests first.** If `peticiones` brings any —someone left it in Rostrum—, answer it before anything else with what the documents and the last report say, with its citation. If the subject is *decidir*, someone left a decision —they accept, approve or take on something, with its deadline—: it changes no signal and is not written in the record; say who took it and when, and which document formalizes it. When you answer it, mark it:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" responder --config <config> --id <request id> --respuesta "<what you answered, in two or three sentences, with its citation>"
```

**3. Run what is due**, in the order the engine gives, following each command: `ea-scan`, `ea-prep`, `ea-minutes`, `ea-mail` or `ea-weekly`.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-ea-wake.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/asistente.py" corrida --config <config> --what ea-wake \
    --salida <estado>/corridas/salida-ea-wake.md \
    --caso what was due \
    --nota "what ran and what it found"
```
