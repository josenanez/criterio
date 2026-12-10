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
| Setup and rhythm · Setup | `/criterio-budget:budget-setup` | Deja a Tomás listo sobre el presupuesto de una entidad — mira la carpeta, hace las preguntas que ningún documento responde y muestra la primera ejecución contra lo aprobado |
| Setup and rhythm · What is due today | `/criterio-budget:budget-wake` | Lo que toca hoy en el presupuesto — contabilidad nueva, comité cerca o la revisión semanal de compromisos — y si no toca nada, se calla |
| FP&A · What changed in the budget | `/criterio-budget:budget-scan` | Procesa presupuesto, ejecución, compromisos, proyecciones y actas, actualiza cada ficha y dice qué señales nuevas aparecieron |
| FP&A · Actual against approved | `/criterio-budget:variance-report` | Aprobado, ejecutado, comprometido, disponible y desviación por área y línea, contra la versión aprobada |
| FP&A · Year-end forecast | `/criterio-budget:forecast` | La proyección al cierre del año: la del área y dos calculadas, al ritmo y al plan, cada una con su supuesto escrito |
| FP&A · Transfers and their minutes | `/criterio-budget:transfer-log` | Cada traslado, adición o reducción del presupuesto con el acta que lo aprueba, y los que no la tienen |
| FP&A · Capex | `/criterio-budget:capex-check` | Los proyectos de inversión que ejecutaron más de lo aprobado y los que ejecutan sin aprobación |
| FP&A · Budget committee pack | `/criterio-budget:budget-committee-pack` | El material del comité de presupuesto como paquete de decisiones: cada una con su cifra, su cita y quién la toma |
| Sharing · Share findings | `/criterio-budget:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Clara · controller | `/criterio-finance:clara` |
| Áurea · treasury | `/criterio-treasury:aurea` |
