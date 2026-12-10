---
description: Ask Remedios (finding follow-up) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cae/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /remedios — Ask Remedios

Whoever works with Remedios does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Remedios can do —the groups of the table below, with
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
`/criterio-remediation:remediation-setup` and run nothing else.

## What Remedios can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-remediation:remediation-setup` | Deja a Remedios lista sobre una entidad — mira la carpeta de auditoría, reconoce el registro de hallazgos y el de riesgos aceptados y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-remediation:remediation-wake` | Lo que toca hoy en el seguimiento — evidencias o informes nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| Finding follow-up · What changed in follow-up | `/criterio-remediation:remediation-scan` | Procesa lo que cambió en el seguimiento, lleva cada evidencia, explicación y hallazgo externo a la ficha del periodo y dice qué señales nuevas aparecieron |
| Finding follow-up · Plans against their date | `/criterio-remediation:action-status` | Cada plan de acción contra su responsable, su fecha y sus reprogramaciones: los que no tienen plan, los vencidos y los que se corren una y otra vez |
| Finding follow-up · Each closure against its evidence | `/criterio-remediation:closure-check` | Cada cierre contra su evidencia y su validación, y los hallazgos que vuelven en el mismo proceso |
| Finding follow-up · Supervisor requests | `/criterio-remediation:supervisor-check` | Los requerimientos del supervisor vencidos sin respuesta y los respondidos tarde |
| Finding follow-up · What the committee needs to know | `/criterio-remediation:committee-brief` | Lo que el comité de auditoría tiene que saber: lo vencido, lo repetido, los riesgos aceptados sin escalar y los hallazgos externos fuera del registro |
| Sharing · Share findings | `/criterio-remediation:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Prudencia · the audit plan | `/criterio-audit-plan:prudencia` |
| Justo · audit engagements | `/criterio-audit-work:justo` |
