---
description: Ask Valeria (from sale to invoice) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cco/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /valeria — Ask Valeria

Whoever works with Valeria does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Valeria can do —the groups of the table below, with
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
`/criterio-revenue:revenue-setup` and run nothing else.

## What Valeria can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-revenue:revenue-setup` | Deja a Valeria lista sobre una entidad — mira la carpeta comercial, reconoce cada exportación del CRM y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-revenue:revenue-wake` | Lo que toca hoy de la venta a la factura — cotizaciones nuevas, un contrato o una factura que no llegó, la liquidación — y si no toca nada, se calla |
| From sale to invoice · What changed in what was sold | `/criterio-revenue:deal-scan` | Procesa las cotizaciones y los pedidos nuevos, actualiza la ficha del periodo y dice qué señales nuevas aparecieron |
| From sale to invoice · Discounts against their policy | `/criterio-revenue:discount-check` | Cada descuento contra el nivel de la matriz que lo cubre y la aprobación que ese nivel pide |
| From sale to invoice · Price against list | `/criterio-revenue:price-list-check` | Las líneas facturadas con un precio distinto del de la lista vigente, o con un producto fuera de la lista |
| From sale to invoice · From won to invoiced | `/criterio-revenue:won-to-invoice` | De lo ganado a lo firmado y a lo facturado: lo ganado sin contrato en las fichas de Fidel y lo firmado sin factura en las de Clara |
| From sale to invoice · Commissions against the plan | `/criterio-revenue:commission-check` | Cada comisión liquidada contra la que da el plan sobre lo ganado y facturado |
| Sharing · Share findings | `/criterio-revenue:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Augusto · the forecast | `/criterio-sales:augusto` |
