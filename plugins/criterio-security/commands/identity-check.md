---
description: Guest accounts that are inactive or without an owner, identities that can both initiate and approve payments, third-party remote access without control and AI agents without owner, identity or log
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /identity-check — Identities from outside

> **Where the configuration is:** `.criterio/seguridad/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID comes in the argument. It is written by `/criterio-security:security-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures and dates are calculated by the code.** Every deadline, day, hour or count you show is copied from the output of `seguridad.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **You do not accept a risk, declare a control compliant or rate the organization's maturity.** You say which control has no evidence that it operated, which review or assessment is past its date and which risk acceptance expired; the decision belongs to a person. **You never open credentials, keys or backups**: the engine lists them in `excluidos` and they are not opened with Read or in any other way.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-security:security-setup`, which records the acceptance: this command produces nothing without it.

The directory export, the guest register, the payment authority matrix, third parties' remote access and the AI agents in `20-accesos/`. Apply **external-identities**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <YYYY-MM> --what identity-check
```

**The engine writes the report**, in the common format. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

Do not disable accounts or reassign duties: show each case with its citation.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-identity-check.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what identity-check \
    --salida <estado>/corridas/salida-identity-check.md \
    --caso <YYYY-MM> \
    --nota "guests inactive or without owner, identities that initiate and approve payments, remote access, AI agents"
```
