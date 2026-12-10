---
description: Ask Fidel (contracts) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-clo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /fidel — Ask Fidel

Whoever works with Fidel does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Fidel can do —the groups of the table below, with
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
`/criterio-legal:legal-setup` and run nothing else.

## What Fidel can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Setup | `/criterio-legal:legal-setup` | Deja a Fidel listo sobre una entidad — mira la carpeta de contratos, hace las preguntas que ningún documento responde y arma las primeras fichas |
| Setup and rhythm · What is due today | `/criterio-legal:legal-wake` | Lo que toca hoy en los contratos — vencimientos y preavisos que entran en la ventana, documentos nuevos — y si no toca nada, se calla |
| Contracts · What changed in the contracts | `/criterio-legal:contract-scan` | Procesa lo que cambió en los contratos, actualiza la ficha de cada uno y dice qué señales nuevas aparecieron |
| Contracts · Contract register | `/criterio-legal:contract-register` | El registro de contratos contra lo que dicen los documentos: contratos sin registro, registros sin documento, estados y valores que no cuadran |
| Contracts · Expiries, notice periods and obligations | `/criterio-legal:obligations-calendar` | Los vencimientos, los preavisos de renovación y las obligaciones de cada contrato, con lo que venció sin evidencia |
| Contracts · Signatures and authority | `/criterio-legal:authority-check` | Quién firmó cada contrato y con qué facultad según la matriz de atribuciones, qué no tiene la firma de las dos partes y qué certificado estaba vencido |
| Contracts · Payments and guarantees | `/criterio-legal:contract-execution` | Lo pagado contra el valor pactado y sus otrosíes, los pagos después de la terminación y cada garantía contra la vigencia que exige el contrato |
| Contracts · Litigation | `/criterio-legal:litigation-watch` | Los procesos judiciales y administrativos: las actuaciones vencidas o próximas, los calificados sin provisión y los que no tienen abogado |
| Contracts · Corporate books | `/criterio-legal:board-minutes` | Las actas de junta y asamblea: las decisiones tomadas sin el quórum de los estatutos y las reformas sin inscribir |
| Sharing · Share findings | `/criterio-legal:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Constanza · compliance | `/criterio-compliance:constanza` |
