---
description: Ask Ofelia (executive assistant) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-ea/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /ofelia — Ask Ofelia

Whoever works with Ofelia does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Ofelia can do —the groups of the table below, with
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
`/criterio-assistant:ea-setup` and run nothing else.

## What Ofelia can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-assistant:ea-setup` | Gets Ofelia ready on an executive's office — looks at the folder, asks the questions no document answers and builds the first records |
| Setup and rhythm · What is due today | `/criterio-assistant:ea-wake` | What is due today in the office — meetings in the window, pending minutes, correspondence deadlines — and if nothing is due, it stays quiet |
| Executive assistant · Process | `/criterio-assistant:ea-scan` | Processes the calendar, the bodies' meetings, the correspondence and the travel, and writes the records with every piece of data cited |
| Executive assistant · The week | `/criterio-assistant:ea-agenda` | The executive's week against their meetings and commitments: overlaps, meetings without material and meetings without minutes |
| Executive assistant · Prepare a meeting | `/criterio-assistant:ea-prep` | The pack for a body's next meeting: what was left open, the missing material and the record of each decision, without ranking the options |
| Executive assistant · Draft minutes | `/criterio-assistant:ea-minutes` | The draft minutes from the notes or the transcript, with every agreement and commitment cited, in 90-borradores |
| Executive assistant · Commitments | `/criterio-assistant:ea-commitments` | The status of management commitments, by body and by owner: overdue without evidence, undated and moved too often |
| Executive assistant · Correspondence | `/criterio-assistant:ea-mail` | The saved correspondence: what asks for an answer and by when, and the draft of the routine answers. It never sends |
| Executive assistant · Travel expenses | `/criterio-assistant:expense-check` | The travel expenses above the policy cap and the ones without support |
| Executive assistant · Weekly summary | `/criterio-assistant:ea-weekly` | The week's summary: what arrived, what is due and what is left to prepare. Only one per week |
| Sharing · Share findings | `/criterio-assistant:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |
