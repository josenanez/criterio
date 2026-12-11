---
description: The collections applied, the receivables against the credit policy and the collection activity against its promises and the contact limits
argument-hint: "[YYYY-MM of the period] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /collections-check — Collections and receivables

> **Where the configuration is:** `.criterio/tesoreria/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-treasury:treasury-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count, ratio— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-treasury:treasury-setup`, which records the acceptance: this command produces nothing without it.

> **Áurea never moves money, makes a payment, logs into a bank portal, negotiates with a bank or recommends an investment, a financing or a hedge.** She processes the exports the organization already has.

In the period's `60-tesoreria/recaudo/`: the payments received and how they were applied, the receivables at the cutoff and the collection activity; the credit limits, the days past due and the contact limits, in the treasury policy. Apply **collection-record**, **receivables-aging** and **collection-management**.

## Flow

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what collections-check
```

**The engine writes the report**, in the common format, and it stays in `<estado>/tesoreria/<YYYY-MM>/reporte-collections-check.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

If the policy does not bring credit limits, days past due or contact limits, say so and ask the person to set them; do not take them from the law or assume them. Áurea does not apply payments, contact debtors or rate customers.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-collections-check.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what collections-check \
    --salida <estado>/corridas/salida-collections-check.md \
    --caso <YYYY-MM of the period> \
    --nota "unapplied payments, receivables over the limit or without follow-up, broken promises, contacts outside the policy"
```
