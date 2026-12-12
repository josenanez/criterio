---
description: Ask Alexis (governance and controls) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-ciso/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /alexis — Ask Alexis

Whoever works with Alexis does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Alexis can do —the groups of the table below, with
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
`/criterio-security:security-setup` and run nothing else.

## What Alexis can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-security:security-setup` | Gets Alexis ready on an entity — looks at the security folder, lists what it excludes, recognizes the statement of applicability and shows the first result |
| Setup and rhythm · What's due today | `/criterio-security:security-wake` | What is due today in the controls — new evidence, a review or an assessment coming due — and if nothing is due, it stays quiet |
| Governance and controls · What changed in security | `/criterio-security:security-scan` | Processes what changed in the security folder, takes the new evidence to the period record and says which new signals appeared |
| Governance and controls · The statement of applicability | `/criterio-security:soa-status` | Each control in the statement of applicability with whether it applies, its status and its owner: the applicable one without an owner |
| Governance and controls · Controls against their evidence | `/criterio-security:control-evidence` | Each applicable control against the evidence that it operated: the one with none and the one whose evidence is stale |
| Governance and controls · Access reviews | `/criterio-security:access-reviews` | Each system against the frequency of its access review: the overdue one and the one never done |
| Governance and controls · Critical third parties | `/criterio-security:third-parties` | Each critical third party against the frequency of its security assessment: the overdue one and the one never done |
| Governance and controls · The risk register | `/criterio-security:risk-register` | Each risk acceptance against its review date: the one that expired |
| Governance and controls · Exceptions | `/criterio-security:exceptions-check` | Control exceptions that expired, have no approval or have no owner |
| Governance and controls · Identities from outside | `/criterio-security:identity-check` | Guest accounts that are inactive or without an owner, identities that can both initiate and approve payments, third-party remote access without control and AI agents without owner, identity or log |
| Sharing · Share findings | `/criterio-security:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Guillermo · vulnerabilities | `/criterio-vulnerability:guillermo` |
| Amparo · response and recovery | `/criterio-resilience:amparo` |
