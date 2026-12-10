---
description: Ask Domingo (assets and vendors) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cto/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /domingo — Ask Domingo

Whoever works with Domingo does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Domingo can do —the groups of the table below, with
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
`/criterio-assets:assets-setup` and run nothing else.

## What Domingo can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-assets:assets-setup` | Deja a Domingo listo sobre una entidad — mira la carpeta de tecnología, reconoce el inventario, las licencias, el cumplimiento y las facturas de los proveedores y la nube, y muestra el primer resultado |
| Setup and rhythm · What is due today | `/criterio-assets:assets-wake` | Lo que toca hoy en los activos y los proveedores — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| Assets and vendors · What changed in the assets | `/criterio-assets:assets-scan` | Procesa lo que cambió en los activos y los proveedores, lleva cada excepción y cada nivel de servicio de un contrato a la ficha del periodo y dice qué señales nuevas aparecieron |
| Assets and vendors · Each asset with its owner and support | `/criterio-assets:asset-check` | Cada activo con su dueño, y cada activo en producción con el soporte de su fabricante o su excepción: lo que corre sin quién responda o sin quién lo soporte |
| Assets and vendors · Each licence against its use | `/criterio-assets:license-check` | Cada software con sus licencias contra las que están en uso: lo que se usa sin licencia y lo que se paga sin usar |
| Assets and vendors · Each vendor against its level | `/criterio-assets:vendor-check` | Cada proveedor contra el nivel de servicio de su contrato, y el incumplimiento contra el crédito en su factura: lo que se pagó completo sin cumplir |
| Assets and vendors · Exit plans | `/criterio-assets:exit-check` | Los proveedores críticos sin plan de salida o con un plan que no se ha probado en el plazo de la política |
| Assets and vendors · The cloud against its budget | `/criterio-assets:cloud-check` | La factura de la nube de cada cuenta contra su presupuesto: la cuenta que se pasó |
| Sharing · Share findings | `/criterio-assets:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Fausto · changes and service | `/criterio-changes:fausto` |
