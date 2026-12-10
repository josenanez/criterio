---
description: Ask Cándido (selection) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-chro/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /candido — Ask Cándido

Whoever works with Cándido does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Cándido can do —the groups of the table below, with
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
`/criterio-talent:talent-setup` and run nothing else.

## What Cándido can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-talent:talent-setup` | Deja a Cándido listo sobre una entidad — mira la carpeta de talento, reconoce los registros de la selección y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-talent:talent-wake` | Lo que toca hoy en la selección — hojas de vida nuevas, una vacante que vence o un reporte con señales abiertas — y si no toca nada, se calla |
| Selection · What changed in selection | `/criterio-talent:talent-scan` | Procesa lo que cambió en la selección, lleva cada hoja de vida nueva a la ficha del periodo y dice qué señales nuevas aparecieron |
| Selection · The search for a vacancy | `/criterio-talent:talent-search` | Arma la búsqueda de una vacante: las cadenas para el buscador de quien recluta y las personas de la base interna con la misma ocupación |
| Selection · CVs against their supporting documents | `/criterio-talent:cv-check` | Cada título, certificación y empleo de las hojas de vida contra su soporte: sin soporte, fechas que no coinciden y certificaciones vencidas |
| Selection · Each candidate against the profile | `/criterio-talent:candidate-fit` | Cada candidato de una vacante contra el perfil, requisito por requisito y con la cita; sin puntaje y sin orden por número |
| Selection · The same assessment for everyone | `/criterio-talent:selection-check` | La evaluación igual para todos: canales, guía de entrevista, pruebas, títulos verificados, referencias, la decisión y la respuesta a cada candidato; sin puntaje y sin orden |
| Selection · Offers | `/criterio-talent:offer-check` | Las ofertas fuera de la banda del perfil sin una excepción aprobada, y las que no tienen banda contra la cual compararse |
| Selection · Data authorisation and retention | `/criterio-talent:privacy-check` | Cada candidato contra su autorización de tratamiento de datos y contra la conservación de la política; lo que llegó y no se debe tratar |
| Selection · Vacancies against their deadline | `/criterio-talent:vacancy-status` | Cada vacante abierta contra el plazo de cobertura de la política: las que lo pasaron |
| Sharing · Share findings | `/criterio-talent:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Norma · job profiles | `/criterio-roles:norma` |
