---
description: Ask Clara (controller) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cfo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /clara — Ask Clara

Whoever works with Clara does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Clara can do —the groups of the table below, with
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
`/criterio-finance:finance-setup` and run nothing else.

## What Clara can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-finance:finance-setup` | Deja a Clara lista sobre una entidad — mira la carpeta, hace las preguntas que ningún documento responde y muestra el primer estado del cierre |
| Setup and rhythm · What is due today | `/criterio-finance:finance-wake` | Lo que toca hoy en el cierre según su ventana — a diario mientras dura, semanal fuera de ella — y si no toca nada, se calla |
| Controller · What changed in the close | `/criterio-finance:close-scan` | Procesa lo que cambió en el periodo, actualiza la ficha del cierre y dice qué señales nuevas aparecieron |
| Controller · Close status | `/criterio-finance:close-status` | El estado del cierre: lo declarado contra lo evidenciado, tarea por tarea del checklist, con la ruta crítica |
| Controller · Bank reconciliation | `/criterio-finance:bank-reconcile` | La conciliación de cada cuenta bancaria del periodo, con sus partidas abiertas por antigüedad y la diferencia sin explicar |
| Controller · Account reconciliation | `/criterio-finance:account-reconcile` | Cada cuenta contra su auxiliar —cartera, proveedores, inventarios, activos fijos, intercompañías— con la diferencia y la antigüedad de sus partidas |
| Controller · Operational reconciliation | `/criterio-finance:ops-reconcile` | Las interfaces del core contra lo contabilizado, lote por lote, y las cuentas puente y por aplicar con su antigüedad y su responsable |
| Controller · Acquirer settlements | `/criterio-finance:acquirer-check` | Las ventas con tarjeta y por pasarela contra la liquidación del adquirente: lo que no se liquidó, el neto que no cuadra y la comisión sobre la tarifa pactada |
| Controller · Trial balance and ledger tie-out | `/criterio-finance:ledger-check` | El cuadre del balance de comprobación y del libro mayor, cuenta por cuenta, y los saldos contrarios a su naturaleza |
| Controller · Electronic invoices | `/criterio-finance:einvoice-check` | Todas las facturas electrónicas del periodo contra la contabilidad —no una muestra—: sin registro, registros sin factura, diferencias y duplicados |
| Controller · Auditor's package | `/criterio-finance:audit-pack` | El índice del paquete del auditor: cada requerimiento con su respuesta, su soporte y su estado; no mueve ni copia archivos |
| Sharing · Share findings | `/criterio-finance:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Tomás · fp&a | `/criterio-budget:tomas` |
| Áurea · treasury | `/criterio-treasury:aurea` |
