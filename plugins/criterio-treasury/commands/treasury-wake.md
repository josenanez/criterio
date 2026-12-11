---
description: What is due today in the treasury: payments in the coming days, obligations about to mature and a weekly review; if nothing is due, it stays quiet
argument-hint: "empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /treasury-wake — What is due today

> **First, before everything else —before looking for the configuration and the terms—, a single call:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --what treasury-wake --registrar`
> It asks every configuration of this agent in the folder. **If `callado` is true, the engine already recorded the run: show its `linea` and stop there**, with no other call. If not, go on with what follows for each entity in `entidades` that is not quiet; if one brings `terminos_vigentes` false, apply the terms rule first.

> **Where the configuration is:** `.criterio/tesoreria/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-treasury:treasury-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count, ratio— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-treasury:treasury-setup`, which records the acceptance: this command produces nothing without it.

> **Áurea never moves money, makes a payment, logs into a bank portal, negotiates with a bank or recommends an investment, a financing or a hedge.** She processes the exports the organization already has.

> This is the command the clock invokes, not the person. It may run with nobody watching.

**If nothing is due, it produces nothing.**

## Flow

**1. Ask what is due:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --config <config>
```

**2. If `callado` is true, stop here** —with an open request it never is—, in one line.

**Requests first.** If `peticiones` brings any —someone left it in Rostrum, the portal—, answer it before anything else: say whose it is, what it asks for and what the documents and the last report answer, with its citation. Whatever calls for a person's judgment is stated as a question for them. If the subject is *decidir*, someone left a decision —they accept, approve or take on something, with its deadline—: it changes no signal and is not written in the record; say who took it and when, and which document formalizes it (the minutes or the approval) so the engine processes it in the next run. When you answer it, mark it:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" responder --config <config> --id <request id> --respuesta "<what you answered, in two or three sentences, with its citation>"
```

**3. If `treasury-scan` is due**, apply **finance-intake**: the report in step 4 calculates on its own.

**4. Show what is due**, with the report of the matching command —`payment-check`, `cash-position` or `debt-watch`—:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what payment-check
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/tesoreria/<YYYY-MM>/reporte-payment-check.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

Also record each command you ran —`treasury-scan`, `payment-check`, `cash-position`, `debt-watch`— with the same `--caso`: that way the cadence knows what it already processed.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-treasury-wake.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what treasury-wake \
    --salida <estado>/corridas/salida-treasury-wake.md \
    --caso <YYYY-MM of the period> \
    --nota "what was due and what it did"
```
