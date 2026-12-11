---
description: Every electronic invoice of the period against the books —not a sample—: unrecorded, records without an invoice, differences and duplicates
argument-hint: "[YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /einvoice-check — Invoices against the books

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Each XML in `30-facturacion/` is processed with its country's official structure —each reader's, with its source, is in **einvoice-matching**— and matched against the entries of the sales, purchases and VAT accounts in the configuration. Apply **einvoice-matching**.

**Honduras has no XML** (decision 0024): before the matching, each invoice in `30-facturacion/` that is not in the close record is converted and extracted to `invoices` applying **close-record**, with its CAI, its authorized range and its issue deadline:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso <YYYY-MM>/30-facturacion
```

The engine validates that data and raises `invoice_outside_authorization` on an invoice received outside its authorization. In Paraguay it raises it from the XML: an invoice received that was issued before its timbrado took effect.

## Flow

If an invoice could not be processed and the person asks why, the engine shows it field by field:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" factura --file <XML path>
```

The period's matching:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <YYYY-MM> --what einvoice-check
```

**The engine writes the report**, in the common format —header, what needs attention, the result, what could not be processed, the questions you asked and the sources— and it stays in `<estado>/cierre/<YYYY-MM>/reporte-einvoice-check.md`. Show it as is. Whatever you add goes before the header, in two or three lines, and carries no figures the report does not bring.

**No tax opinion.** Clara does not say whether an expense is deductible, which rate applies or how a difference is treated: what calls for tax judgment stays as a question for the person. Nor does she state from memory a rate, a deadline or the value of a tax unit.

In Ecuador, the vouchers that are not invoices —notes, withholdings, delivery guides— are identified by their access key, and in Peru the credit note by its series and number; their values are not matched in this version: the report counts them separately.

## Leave the run recorded

The last thing, always. Write in `<estado>/corridas/salida-einvoice-check.md` **what you showed the person, as is and in full**, and record the run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what einvoice-check \
    --salida <estado>/corridas/salida-einvoice-check.md \
    --caso <YYYY-MM> \
    --nota "invoices processed, matched and signals"
```
