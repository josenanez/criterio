---
description: Ask Norma (job profiles) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-chro/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /norma — Ask Norma

Whoever works with Norma does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Norma can do —the groups of the table below, with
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
`/criterio-roles:roles-setup` and run nothing else.

## What Norma can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-roles:roles-setup` | Deja a Norma lista sobre una entidad — mira la carpeta de talento, reconoce el estándar de ocupaciones y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-roles:roles-wake` | Lo que toca hoy en los perfiles — perfiles nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| Job profiles · What changed in the profiles | `/criterio-roles:roles-scan` | Procesa lo que cambió en los perfiles de cargo, lleva cada perfil nuevo a la ficha del periodo y dice qué señales nuevas aparecieron |
| Job profiles · A new profile from its occupation | `/criterio-roles:profile-build` | Arma el borrador de un perfil de cargo desde la ocupación de su estándar, con cada requisito atado a una tarea, para que una persona lo apruebe |
| Job profiles · Profiles against their occupation | `/criterio-roles:profile-check` | Cada perfil de cargo contra la ocupación de su estándar: sin ocupación, lo que no recoge, requisitos sin tarea, estudios que no corresponden y la revisión vencida |
| Job profiles · What a profile cannot ask for | `/criterio-roles:profile-language` | Cada requisito de los perfiles contra los datos sensibles de la ley del país y lo que la política prohíbe pedir |
| Job profiles · The profile map | `/criterio-roles:profile-map` | Los perfiles de la organización por ocupación: los que se solapan y las ocupaciones afines que no tienen perfil |
| Job profiles · Salary bands | `/criterio-roles:salary-check` | Los salarios fuera de su banda, los perfiles sin banda y las diferencias sin justificar entre personas del mismo perfil |
| Sharing · Share findings | `/criterio-roles:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Cándido · selection | `/criterio-talent:candido` |
