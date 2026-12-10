---
description: Ask Prudencia (the audit plan) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cae/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /prudencia — Ask Prudencia

Whoever works with Prudencia does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Prudencia can do —the groups of the table below, with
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
`/criterio-audit-plan:plan-setup` and run nothing else.

## What Prudencia can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-audit-plan:plan-setup` | Deja a Prudencia lista sobre una entidad — mira la carpeta de auditoría, reconoce el universo, la matriz y el plan y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-audit-plan:plan-wake` | Lo que toca hoy en el plan — actas nuevas o un reporte con señales abiertas — y si no toca nada, se calla |
| The audit plan · What changed in the plan | `/criterio-audit-plan:plan-scan` | Procesa lo que cambió en el plan, lleva cada acta nueva a la ficha del periodo y dice qué señales nuevas aparecieron |
| The audit plan · The plan against the risks | `/criterio-audit-plan:plan-coverage` | El plan contra la matriz de riesgos y el universo auditable: riesgos altos sin trabajo, unidades fuera de su ciclo, la evaluación de riesgos vencida y las áreas que el plan no considera |
| The audit plan · Audit universe | `/criterio-audit-plan:universe-check` | Los riesgos de la matriz asignados a unidades que el universo auditable no tiene |
| The audit plan · Plan progress and changes | `/criterio-audit-plan:plan-status` | Cada trabajo del plan contra sus fechas y cada cambio al plan contra el acta que lo aprueba |
| The audit plan · The plan's hours | `/criterio-audit-plan:plan-capacity` | Las horas del plan contra la capacidad del equipo, y el requisito temático vigente de cada trabajo de aseguramiento |
| The audit plan · The external quality assessment | `/criterio-audit-plan:quality-status` | La última evaluación externa de calidad y cuándo toca la siguiente, contra los cinco años de la norma 8.4 |
| Sharing · Share findings | `/criterio-audit-plan:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Justo · audit engagements | `/criterio-audit-work:justo` |
| Remedios · finding follow-up | `/criterio-remediation:remedios` |
