---
description: What is due today in the close according to its window — daily while it lasts, weekly outside it — and if nothing is due, it stays quiet
argument-hint: "[YYYY-MM-DD to simulate another day]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /finance-wake — What is due today

> **First, before everything else —before looking for the configuration and the terms—, a single call:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --what finance-wake --registrar`
> It asks every configuration of this agent in the folder. **If `callado` is true, the engine already recorded the run: show its `linea` and stop there**, with no other call. If not, go on with what follows for each entity in `entidades` that is not quiet; if one brings `terminos_vigentes` false, apply the terms rule first.

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

> This is the command the clock invokes, not the person. It may run with nobody watching.

**If nothing is due, it produces nothing.** Staying quiet when nothing happened is what keeps an agent that runs every day installed the following month.

## Flow

**1. Ask what is due.** It is date arithmetic, so do not decide it yourself:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --config <config>
```

**2. If `callado` is true, stop here** —with an open request it never is—, in one line: what you checked and when you come back.

**Requests first.** If `peticiones` brings any —someone left it in Rostrum, the portal—, answer it before anything else: say whose it is, what it asks for and what the documents and the last report answer, with its citation. Whatever calls for a person's judgment is stated as a question for them. If the subject is *decidir*, someone left a decision —they accept, approve or take on something, with its deadline—: it changes no signal and is not written in the record; say who took it and when, and which document formalizes it (the minutes or the approval) so the engine processes it in the next run. When you answer it, mark it:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" responder --config <config> --id <request id> --respuesta "<what you answered, in two or three sentences, with its citation>"
```

**3. If `close-scan` is due**, apply **finance-intake** and run the sweep:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" inventario --config <config>
```

**4. Show the status**, only if there are new signals or something changed:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what close-status
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-close-status.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-finance-wake.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what finance-wake \
    --salida <estado>/corridas/salida-finance-wake.md \
    --caso <YYYY-MM> \
    --nota "what was due and what it did"
```


If you ran the sweep, also record it as `close-scan` and the status as `close-status`, with the same `--caso`: that way the cadence knows it already ran today.
