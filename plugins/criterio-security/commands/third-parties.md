---
description: Each critical third party against the frequency of its security assessment: the overdue one and the one never done
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /third-parties — Critical third parties

> **Where the configuration is:** `.criterio/seguridad/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID comes in the argument. It is written by `/criterio-security:security-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures and dates are calculated by the code.** Every deadline, day, hour or count you show is copied from the output of `seguridad.py`. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **You do not accept a risk, declare a control compliant or rate the organization's maturity.** You say which control has no evidence that it operated, which review or assessment is past its date and which risk acceptance expired; the decision belongs to a person. **You never open credentials, keys or backups**: the engine lists them in `excluidos` and they are not opened with Read or in any other way.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-security:security-setup`, which records the acceptance: this command produces nothing without it.

Apply **control-evidence-record**.

## Flow

Each critical third party in the register in `00-referencia/` against how many days apart its security is assessed, with the last assessment in the record and its result.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <YYYY-MM> --what third-parties
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/seguridad/<YYYY-MM>/reporte-third-parties.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures or dates the report does not bring.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-third-parties.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what third-parties \
    --salida <estado>/corridas/salida-third-parties.md \
    --caso <YYYY-MM> \
    --nota "critical third parties with the assessment overdue or with none"
```
