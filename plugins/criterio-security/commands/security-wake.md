---
description: What is due today in the controls — new evidence, a review or an assessment coming due — and if nothing is due, it stays quiet
argument-hint: "[YYYY-MM-DD to simulate another day]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /security-wake — What is due today

> **First, before everything else —before looking for the configuration and the terms—, a single call:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" despertar --what security-wake --registrar`
> It asks every configuration of this agent in the folder. **If `callado` is true, the engine already recorded the run: show its `linea` and stop there**, with no other call. If not, go on with what follows for each entity in `entidades` that is not quiet; if one brings `terminos_vigentes` false, apply the terms rule first.

> **Where the configuration is:** `.criterio/seguridad/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID comes in the argument. It is written by `/criterio-security:security-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures and dates are calculated by the code.** Every deadline, day, hour or count you show is copied from the output of `seguridad.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **You do not accept a risk, declare a control compliant or rate the organization's maturity.** You say which control has no evidence that it operated, which review or assessment is past its date and which risk acceptance expired; the decision belongs to a person. **You never open credentials, keys or backups**: the engine lists them in `excluidos` and they are not opened with Read or in any other way.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-security:security-setup`, which records the acceptance: this command produces nothing without it.

> This is the command the clock invokes, not the person. It may run with nobody watching.

**If nothing is due, it produces nothing.**

## Flow

**1. Ask what is due:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" despertar --config <config>
```

**2. If `callado` is true, stop here** —with an open request it never is—, in one line.

**Requests first.** If `peticiones` brings any —someone left it in Rostrum, the portal—, answer it before anything else: say whose it is, what it asks for and what the documents and the last report answer, with its citation. Whatever calls for a person's judgment is stated as a question for them. If the subject is *decidir*, someone left a decision —they accept, approve or take on something, with its deadline—: it changes no signal and is not written in the record; say who took it and when, and which document formalizes it (the minutes or the approval) so the engine processes it in the next run. When you answer it, mark it:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" responder --config <config> --id <request id> --respuesta "<what you answered, in two or three sentences, with its citation>"
```

**3. If `security-scan` is due**, run its full flow: the inventory, what is excluded and what goes to the record.

**4. Show what is due** —`toca` says which: soa-status, control-evidence, access-reviews, third-parties or risk-register—, one report per command:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <YYYY-MM> --what <comando>
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/seguridad/<YYYY-MM>/reporte-<comando>.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-security-wake.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what security-wake \
    --salida <estado>/corridas/salida-security-wake.md \
    --caso <YYYY-MM> \
    --nota "what was due and what it did"
```


Also record each command you ran —`security-scan` and those in `toca`— with the same `--caso`.
