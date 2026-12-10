---
description: Ask Augusto (the forecast) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cco/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /augusto — Ask Augusto

Whoever works with Augusto does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Augusto can do —the groups of the table below, with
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
`/criterio-sales:sales-setup` and run nothing else.

## What Augusto can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-sales:sales-setup` | Deja a Augusto listo sobre una entidad — mira la carpeta comercial, reconoce cada exportación del CRM y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-sales:sales-wake` | Lo que toca hoy en el embudo — una exportación nueva, un acta del comité, el cierre del periodo — y si no toca nada, se calla |
| The forecast · What changed in the pipeline | `/criterio-sales:pipeline-scan` | Procesa lo que cambió en las exportaciones del CRM y en la evidencia, actualiza la ficha del periodo y dice qué señales nuevas aparecieron |
| The forecast · The pipeline against its evidence | `/criterio-sales:pipeline-check` | Cada oportunidad contra la evidencia de su etapa: la que no la tiene, la detenida y la que corre su cierre |
| The forecast · The forecast against its backing | `/criterio-sales:forecast-check` | El pronóstico comprometido contra lo que lo sostiene: lo cerrado y lo ponderado con evidencia, oportunidad por oportunidad |
| The forecast · The target against what closed | `/criterio-sales:target-check` | La meta del periodo contra lo cerrado al corte, por línea y nunca por persona |
| The forecast · Lost accounts | `/criterio-sales:churn-check` | Los clientes perdidos sin motivo registrado y los que siguen con oportunidades abiertas en el embudo |
| Sharing · Share findings | `/criterio-sales:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Valeria · from sale to invoice | `/criterio-revenue:valeria` |
