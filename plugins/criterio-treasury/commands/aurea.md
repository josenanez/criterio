---
description: Ask Áurea (treasury) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cfo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /aurea — Ask Áurea

Whoever works with Áurea does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Áurea can do —the groups of the table below, with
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
`/criterio-treasury:treasury-setup` and run nothing else.

## What Áurea can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-treasury:treasury-setup` | Deja a Áurea lista sobre la tesorería de una entidad — mira la carpeta, hace las preguntas que ningún documento responde y muestra la primera posición de caja |
| Setup and rhythm · What is due today | `/criterio-treasury:treasury-wake` | Lo que toca hoy en la tesorería: pagos de los próximos días, obligaciones por vencer y una revisión semanal; si no toca nada, se calla |
| Treasury · What changed in treasury | `/criterio-treasury:treasury-scan` | Procesa extractos, programa de pagos, flujo proyectado y el registro de deuda, y dice qué señales nuevas aparecieron en la tesorería |
| Treasury · Cash position | `/criterio-treasury:cash-position` | La caja de cada cuenta contra su mínimo y su proyección, la consolidada y la exposición en otras monedas contra su límite |
| Treasury · Payments and who approves them | `/criterio-treasury:payment-check` | Cada pago programado contra los aprobadores que pide la política para su monto y contra la matriz de firmas |
| Treasury · Debt and its covenants | `/criterio-treasury:debt-watch` | La deuda y las inversiones contra su vencimiento, y cada covenant calculado desde el balance del periodo que cierra Clara |
| Treasury · Collections and receivables | `/criterio-treasury:collections-check` | El recaudo aplicado, la cartera contra la política de crédito y la gestión de cobranza contra sus promesas y los límites de contacto |
| Sharing · Share findings | `/criterio-treasury:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Clara · controller | `/criterio-finance:clara` |
| Tomás · fp&a | `/criterio-budget:tomas` |
