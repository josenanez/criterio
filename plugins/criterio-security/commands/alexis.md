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
| Setup and rhythm · Setup | `/criterio-security:security-setup` | Deja a Alexis listo sobre una entidad — mira la carpeta de seguridad, lista lo que excluye, reconoce la declaración de aplicabilidad y muestra el primer resultado |
| Setup and rhythm · What's due today | `/criterio-security:security-wake` | Lo que toca hoy en los controles — evidencia nueva, una revisión o una evaluación que vence — y si no toca nada, se calla |
| Governance and controls · What changed in security | `/criterio-security:security-scan` | Procesa lo que cambió en la carpeta de seguridad, lleva la evidencia nueva a la ficha del periodo y dice qué señales nuevas aparecieron |
| Governance and controls · The statement of applicability | `/criterio-security:soa-status` | Cada control de la declaración de aplicabilidad con si aplica, su estado y su responsable: el aplicable sin responsable |
| Governance and controls · Controls against their evidence | `/criterio-security:control-evidence` | Cada control aplicable contra la evidencia de que operó: el que no tiene ninguna y el que la tiene vencida |
| Governance and controls · Access reviews | `/criterio-security:access-reviews` | Cada sistema contra la frecuencia de su revisión de accesos: la vencida y la que nunca se hizo |
| Governance and controls · Critical third parties | `/criterio-security:third-parties` | Cada tercero crítico contra la frecuencia de su evaluación de seguridad: la vencida y la que nunca se hizo |
| Governance and controls · The risk register | `/criterio-security:risk-register` | Cada aceptación de riesgo contra su fecha de revisión: la que venció |
| Governance and controls · Exceptions | `/criterio-security:exceptions-check` | Las excepciones a los controles vencidas, sin aprobación o sin responsable |
| Governance and controls · Identities from outside | `/criterio-security:identity-check` | Guest accounts that are inactive or without an owner, identities that can both initiate and approve payments, third-party remote access without control and AI agents without owner, identity or log |
| Sharing · Share findings | `/criterio-security:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Guillermo · vulnerabilities | `/criterio-vulnerability:guillermo` |
| Amparo · response and recovery | `/criterio-resilience:amparo` |
