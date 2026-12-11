---
description: Ask Áurea (treasury) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cfo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /aurea — Ask Áurea

Whoever works with Áurea does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Áurea can do —the groups of the table below, with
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
`/criterio-treasury:treasury-setup` and run nothing else.

## What Áurea can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-treasury:treasury-setup` | Gets Áurea ready for an entity's treasury — looks at the folder, asks the questions no document answers and shows the first cash position |
| Setup and rhythm · What is due today | `/criterio-treasury:treasury-wake` | What is due today in the treasury: payments in the coming days, obligations about to mature and a weekly review; if nothing is due, it stays quiet |
| Treasury · What changed in treasury | `/criterio-treasury:treasury-scan` | Processes statements, the payment schedule, the projected cash flow and the debt register, and says which new signals appeared in the treasury |
| Treasury · Cash position | `/criterio-treasury:cash-position` | The cash in each account against its minimum and its forecast, the consolidated cash and the exposure in other currencies against its limit |
| Treasury · Payments and who approves them | `/criterio-treasury:payment-check` | Each scheduled payment against the approvers the policy requires for its amount and against the signature matrix |
| Treasury · Debt and its covenants | `/criterio-treasury:debt-watch` | The debt and the investments against their maturity, and each covenant calculated from the trial balance of the period Clara closes |
| Treasury · Collections and receivables | `/criterio-treasury:collections-check` | The collections applied, the receivables against the credit policy and the collection activity against its promises and the contact limits |
| Sharing · Share findings | `/criterio-treasury:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Clara · controller | `/criterio-finance:clara` |
| Tomás · fp&a | `/criterio-budget:tomas` |
