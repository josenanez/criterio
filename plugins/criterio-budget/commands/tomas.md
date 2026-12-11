---
description: Ask Tomás (fp&a) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cfo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /tomas — Ask Tomás

Whoever works with Tomás does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Tomás can do —the groups of the table below, with
their labels and without command names— and ask what the person needs.

**2. With an argument, pick from the table the command that does it.** Before picking, look in the
table for **all** the ones that fit, not only the first:

- **Two or more possible:** ask which, with their labels, and run nothing. A general request
  —«review», «what is going on with», «how is it going»— that does not name what tells two commands
  apart has two possible answers even if one seems more likely. Do not guess: running the wrong one
  costs more than a question.
- **But if the request names what sets one apart** —«the pipeline», «the bank», «the invoices», the
  word of its label—, it is that one, even if another touches the same subject: do not ask.
- **Only one:** say in one line which one you will run and why —«This is *<label>*: I am running
  `/<command>`»— and run it with the tool that runs commands, passing as argument whatever part of the
  request it can use. If you cannot invoke it, tell the person exactly what to type.
- **It belongs to another agent of the family:** say so in one line and give its entry, from the second table.
- **None:** say so in one line. Do not improvise the work with what is in the conversation.

**One command at a time, no parallel subagents.**

**3. What the request does not say is not made up.** If the command needs something the request does not
carry —a period, a project, a path—, the command itself asks for it.

**4. If the chosen command answers that the configuration is missing**, offer
`/criterio-budget:budget-setup` and run nothing else.

## What Tomás can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-budget:budget-setup` | Gets Tomás ready for an entity's budget — looks at the folder, asks the questions no document answers and shows the first actuals against what was approved |
| Setup and rhythm · What is due today | `/criterio-budget:budget-wake` | What is due today in the budget — new accounting data, a committee coming up or the weekly review of commitments — and if nothing is due, it stays quiet |
| FP&A · What changed in the budget | `/criterio-budget:budget-scan` | Processes budget, execution, commitments, forecasts and minutes, updates each record and says which new signals appeared |
| FP&A · Actual against approved | `/criterio-budget:variance-report` | Approved, spent, committed, available and variance by area and line, against the approved version |
| FP&A · Year-end forecast | `/criterio-budget:forecast` | The year-end forecast: the area's and two calculated ones, at run rate and at plan, each with its written assumption |
| FP&A · Transfers and their minutes | `/criterio-budget:transfer-log` | Each budget transfer, addition or reduction with the minutes that approve it, and the ones that have none |
| FP&A · Capex | `/criterio-budget:capex-check` | The capital projects that spent more than approved and the ones spending without approval |
| FP&A · Budget committee pack | `/criterio-budget:budget-committee-pack` | The budget committee material as a pack of decisions: each one with its figure, its citation and who takes it |
| Sharing · Share findings | `/criterio-budget:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Clara · controller | `/criterio-finance:clara` |
| Áurea · treasury | `/criterio-treasury:aurea` |
