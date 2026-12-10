---
description: Ask Severo (risk appetite) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cro/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /severo — Ask Severo

Whoever works with Severo does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Severo can do —the groups of the table below, with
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
`/criterio-risk-appetite:appetite-setup` and run nothing else.

## What Severo can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-risk-appetite:appetite-setup` | Deja a Severo listo sobre una entidad — mira la carpeta de riesgos, reconoce la matriz, los límites y la exposición y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-risk-appetite:appetite-wake` | Lo que toca hoy en el apetito por riesgo — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| Risk appetite · What changed in the appetite | `/criterio-risk-appetite:appetite-scan` | Procesa lo que cambió en el apetito por riesgo, lleva la revisión de la declaración y cada exceso aprobado a la ficha del periodo y dice qué señales nuevas aparecieron |
| Risk appetite · Each exposure against its limit | `/criterio-risk-appetite:limit-check` | Cada exposición contra su límite y su plan: los límites excedidos sin plan de acción ni aprobación, y los reportes fuera del plazo del marco |
| Risk appetite · The framework and the statement | `/criterio-risk-appetite:framework-check` | El marco y la declaración: los límites sin dueño o con la revisión vencida, y la declaración de apetito que la junta no revisó en el plazo del marco |
| Risk appetite · Each high risk with its limit | `/criterio-risk-appetite:coverage-check` | Cada riesgo alto o crítico de la matriz con su límite o su indicador clave: los que no tienen con qué medirse |
| Risk appetite · Model inventory | `/criterio-risk-appetite:model-check` | El inventario de modelos, incluidos los de IA: los que están en producción sin validar o con la validación vencida, sin dueño o validados por quien los desarrolló |
| Sharing · Share findings | `/criterio-risk-appetite:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Casandra · indicators and events | `/criterio-risk-events:casandra` |
