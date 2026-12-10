---
description: Ask Alba (product manager) in your own words — it says which command does it and runs it
argument-hint: "[what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-pmo/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /alba — Ask Alba

Whoever works with Alba does not need to know what each command is called: they say what they need and
this command takes them to the right one. **It does not do the work itself and writes nothing**: the chosen
command does it, with its engine and its rules. Speak to the person in the language they use.

## Flow

**1. With no argument**, show on one screen what Alba can do —the groups of the table below, with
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
`/criterio-product:product-setup` and run nothing else.

## What Alba can do

| For | Command | What it does |
|---|---|---|
| Setup and rhythm · Instalación | `/criterio-product:product-setup` | Deja a Alba lista para trabajar sobre un producto — mira qué hay escrito, hace cuatro preguntas, y contrasta la definición contra la evidencia que exista |
| Setup and rhythm · Qué toca hoy | `/criterio-product:product-wake` | Lo que toca hoy en tu producto — la revisión del registro, el comité, y lo que cruzó un umbral sin que nadie hiciera nada |
| Descubrimiento · Descubrimiento: entrevistas | `/criterio-product:product-discovery` | Convierte entrevistas, tickets y notas en temas con la cita de quién lo dijo, y dice qué tema lleva meses dicho sin que nadie lo haya convertido en nada |
| Descubrimiento · Requerimientos | `/criterio-product:product-requirements` | El registro de requerimientos con sus vacíos — sin doliente, sin criterio de aceptación, aceptado sin que nadie lo haya pedido, y lo que lleva meses sin que nadie lo decida |
| Descubrimiento · Intención, especificación y plan | `/criterio-product:intent-check` | La cadena de cada requerimiento según el AI-Native SDLC Playbook: intent.md, spec.md y plan.md, con la especificación sin intención, la intención que cambió después y lo que se construye sin plan |
| Definición del producto · Definición | `/criterio-product:product-definition` | Contrasta la definición del producto contra la evidencia de demanda que exista — qué se sostiene, qué se sostiene en un supuesto, qué no está dicho en ninguna parte, y dónde el negocio y los datos no coinciden |
| Definición del producto · Especificación | `/criterio-product:product-spec` | El borrador de especificación desde el registro, con criterios de aceptación verificables, los vacíos señalados en vez de rellenados, y lo que ninguna sección cubre |
| Definición del producto · Caso de negocio | `/criterio-product:product-business-case` | La estructura del caso de negocio y sus vacíos, con cada cifra citada al documento del que sale — las cifras son del negocio, no del agente |
| Definición del producto · Acta de constitución | `/criterio-product:product-charter` | El borrador del acta de constitución desde el requerimiento aceptado — el momento en que un producto se vuelve proyecto, nace la ficha y el escritor cambia de manos |
| Trazas con proyectos · Trazas con proyectos | `/criterio-product:product-trace` | La cadena requerimiento → decisión → proyecto → entregable, y las dos brechas que nadie encuentra solo — lo decidido que nadie construye, y el proyecto cuya ficha dice que está haciendo otro producto |
| Trazas con proyectos · Solapamientos entre productos | `/criterio-product:product-overlap` | Dónde tu producto y otro se pisan — la misma métrica contada dos veces, el mismo proyecto construyendo para dos dueños, y el mismo segmento |
| Publicar a la PMO · Publicar la ficha | `/criterio-product:product-publish` | Publica la ficha de tu producto donde los demás productos la puedan leer, con lo mínimo para cruzar y nada más |
| Sharing · Share findings | `/criterio-product:share-findings` | Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent |

## The other agents of the family

| Agent | Their entry |
|---|---|
| Vera · project director | `/criterio-portfolio:vera` |
| Samuel · project manager | `/criterio-project:samuel` |
