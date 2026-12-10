---
description: Ask Justo (audit engagements) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cae/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /justo — Ask Justo

Whoever works with Justo does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Justo can do —the groups of the table below, with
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
`/criterio-audit-work:work-setup` and run nothing else.

## What Justo can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-audit-work:work-setup` | Deja a Justo listo sobre una entidad — mira la carpeta de auditoría, reconoce los trabajos y el equipo y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-audit-work:work-wake` | Lo que toca hoy en los trabajos — documentos nuevos de un trabajo o un reporte con señales abiertas — y si no toca nada, se calla |
| Audit engagements · What changed in the engagements | `/criterio-audit-work:work-scan` | Procesa lo que cambió en los trabajos, lleva cada hallazgo nuevo o cambiado a la ficha del periodo y dice qué señales nuevas aparecieron |
| Audit engagements · Each finding and its elements | `/criterio-audit-work:finding-check` | Cada hallazgo con su criterio, su condición, su causa, su efecto y su prioridad, y su prioridad contra la que da la metodología |
| Audit engagements · The program and the papers | `/criterio-audit-work:workpaper-check` | El programa de cada trabajo y su aprobación, cada paso con su papel, cada papel con su revisión y cada hallazgo con un papel que existe |
| Audit engagements · Sampling | `/criterio-audit-work:sample-check` | Las muestras de auditoría que su semilla no reproduce, las aleatorias sin semilla y las que no llegan al mínimo de la metodología |
| Audit engagements · The report against the papers | `/criterio-audit-work:report-check` | El informe de cada trabajo contra sus papeles: el hallazgo que falta o sobra, la prioridad y las cifras que no coinciden |
| Audit engagements · Assignments and objectivity | `/criterio-audit-work:objectivity-check` | Cada auditor asignado a un trabajo de aseguramiento contra lo que tuvo a su cargo en los doce meses anteriores |
| Sharing · Share findings | `/criterio-audit-work:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Prudencia · the audit plan | `/criterio-audit-plan:prudencia` |
| Remedios · finding follow-up | `/criterio-remediation:remedios` |
