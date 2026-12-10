---
description: Ask Próspero (what is invested) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cmo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /prospero — Ask Próspero

Whoever works with Próspero does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Próspero can do —the groups of the table below, with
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
`/criterio-campaigns:campaigns-setup` and run nothing else.

## What Próspero can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-campaigns:campaigns-setup` | Deja a Próspero listo sobre una entidad — mira la carpeta de mercadeo, reconoce el plan, las facturas de pauta y la exportación de la plataforma y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-campaigns:campaigns-wake` | Lo que toca hoy en las campañas — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| What is invested · What changed in the campaigns | `/criterio-campaigns:campaigns-scan` | Procesa lo que cambió en las campañas, lleva cada resultado nuevo del informe a la ficha del periodo y dice qué señales nuevas aparecieron |
| What is invested · Each campaign against its budget | `/criterio-campaigns:budget-check` | Cada campaña contra su presupuesto, su meta y su fecha de fin: las que se pasaron, las que siguieron y las que no miden nada |
| What is invested · Each invoice with its campaign | `/criterio-campaigns:invoice-check` | Cada factura de pauta con su campaña y su orden de compra: la pauta facturada sin campaña ni orden |
| What is invested · Each result against the platform | `/criterio-campaigns:result-check` | Cada resultado del informe de mercadeo contra la exportación de la plataforma al mismo corte: el que no se sostiene |
| What is invested · Attribution | `/criterio-campaigns:attribution-check` | Las conversiones que dos campañas cuentan como suyas y las que no tienen campaña, con las conversiones atribuidas a cada campaña |
| Sharing · Share findings | `/criterio-campaigns:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Lucía · what is advertised | `/criterio-claims:lucia` |
