---
description: Ask Custodia (data governance) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cdo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /custodia — Ask Custodia

Whoever works with Custodia does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Custodia can do —the groups of the table below, with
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
`/criterio-data-governance:governance-setup` and run nothing else.

## What Custodia can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-data-governance:governance-setup` | Deja a Custodia lista sobre una entidad — mira la carpeta de datos, reconoce el catálogo y el registro de bases personales y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-data-governance:governance-wake` | Lo que toca hoy en el gobierno de los datos — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| Data governance · What changed in governance | `/criterio-data-governance:governance-scan` | Procesa lo que cambió en el gobierno de los datos, lleva cada política, cada plazo y cada término nuevo a la ficha del periodo y dice qué señales nuevas aparecieron |
| Data governance · Each dataset with its owner | `/criterio-data-governance:catalog-check` | Cada conjunto del catálogo con su dueño de negocio y su clasificación de confidencialidad: los que no tienen quién responda por ellos |
| Data governance · Policies and periods | `/criterio-data-governance:retention-check` | Cada política contra su fecha de revisión y cada conjunto contra el plazo de conservación de su tipo: lo vencido y lo que se conserva de más |
| Data governance · The glossary and the register | `/criterio-data-governance:glossary-check` | Cada término de los informes contra el glosario de negocio y cada base con datos personales contra el registro de la organización |
| Data governance · AI uses | `/criterio-data-governance:ai-use-check` | Los usos de IA sin dueño, y los que procesan datos personales sin base legal o sin evaluación de impacto |
| Sharing · Share findings | `/criterio-data-governance:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Ariadna · quality and lineage | `/criterio-data-quality:ariadna` |
