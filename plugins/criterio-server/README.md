<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/logotipo-oscuro.svg"><img src="../../docs/img/marca/logotipo-claro.svg" alt="Criterio" height="48"></picture>

# Rostrum · the portal for every family

<img src="../../docs/img/en/robot-rostrum.gif" alt="Rostrum" width="220" align="right">

**What the agents already wrote, for whoever does not open a folder.**

<!-- agente:nombre · generado por scripts/familias.py; no se edita a mano -->
**The name.** Rostrum, from the Latin *rostrum*, the speakers’ platform of the Roman forum: it holds up what is already written, where others can read it.
<!-- /agente:nombre -->

A rostrum does not measure, correct or opine: it **holds up what is already written, at the
height of whoever is going to read it.** That is why it is called that — and if it ever computed
anything, the name would stop being true.

[Español](README.es.md) · `criterio-server` · Apache 2.0 · One per organisation

**Status: built and tested, with all twelve families.** The PMO family's
portal has existed since 0.2 and has been tested end to end in every round since 0.3.9; the map
is tested by its selftest across several families at once —and that Ofelia's office and internal audit stay out unless their configuration says otherwise—, and the demo brings it up with all twelve families and their 27 agents.
The decision is in [ADR 0010](../../docs/decisions/0010-rostrum-plugin-propio.md) (Spanish).

---

![Rostrum: what is written, for whoever does not open a folder](../../docs/img/en/servidor.png)

Every agent leaves what it produces as files in its state: Vera's report, Clara's and Tomás's
reports, Fidel's calendar, Constanza's compliance status. That serves whoever ran it and nobody
else. **A sponsor does not open a folder of files**: they open a link, or they open nothing.

**Rostrum** turns those files into **a single portal for every family**, and — this is what
changes how it gets used — **it lets anyone leave any agent a written question.**

## How it works

| | |
|---|---|
| **The map says what is served** | `server-setup` finds each agent's configuration in the working folder, `.criterio/<area>/[<instance>/]config.json`, and each one says where its state is. The person confirms and the map is saved in `.criterio/rostrum/config.json`. Whatever is not on the map is not served |
| **The agents come from their family** | Who each agent is, its groups and its commands come from `agentes.json`, written from the families. The server carries no agent written by hand: a new family joins the map by scanning again |
| **They all write the same way** | Every agent leaves its runs, its reports, what falls due and its requests with the same schema, which is why the portal serves them without knowing which family they belong to |

## The commands

| Command | What it delivers |
|---|---|
| `/criterio-server:server-setup` | The map: which agents of which families are in the working folder and where each one's state is |
| `/criterio-server:server-start` | The portal running on the map, and what to ask the organisation for to publish it |
| `/criterio-server:server-demo` | The five-minute demo: a test organisation with the agents of all twelve families already run, and Rostrum on it, without processing any document of yours |

## Install

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-server@criterio
/criterio-server:server-setup
/criterio-server:server-start
```

First each family with its own setup —`portfolio-setup`, `finance-setup`, `legal-setup`…—; then
the map; then the portal. **Rostrum produces nothing: it holds it up.** By hand, it is what the
commands do:

```
python3 scripts/mapa.py descubrir --raiz <working folder>
python3 scripts/mapa.py guardar   --raiz <working folder>
python3 scripts/servidor.py --mapa <working folder>/.criterio/rostrum/config.json
```

It listens on `127.0.0.1:8787`, **only on your machine**, and stops with Ctrl-C. If the port is
taken, `--puerto 8788`. Whoever has only the PMO family can raise it as before, without a map:
`servidor.py --informe <folder> --estado <state> --config <file>`.

## How each family enters

No family is programmed into the server. Each agent, when its setup runs, leaves its
configuration in the working folder and marks the root folder of its documents; `server-setup`
finds those configurations, shows them to you and saves the map. A new family or entity enters by
running `server-setup` again.

<!-- servidor:familias · generado por scripts/familias.py; no se edita a mano -->
| Family | Agent | Its setup | Leaves its configuration in | Marks its root folder with |
|---|---|---|---|---|
| **Criterio PMO** · Project governance | Vera | `/criterio-portfolio:portfolio-setup` | `.criterio/portafolio/` | `_CRITERIO_PORTAFOLIO.txt` |
| **Criterio PMO** · Project governance | Samuel | `/criterio-project:pm-setup` | `.criterio/proyecto/<instance>/` | `_CRITERIO_PROYECTO.txt` |
| **Criterio PMO** · Project governance | Alba | `/criterio-product:product-setup` | `.criterio/producto/<instance>/` | `_CRITERIO_PRODUCTO.txt` |
| **Criterio CFO** · The finance area | Clara | `/criterio-finance:finance-setup` | `.criterio/finanzas/<instance>/` | `_CRITERIO_FINANZAS.txt` |
| **Criterio CFO** · The finance area | Tomás | `/criterio-budget:budget-setup` | `.criterio/presupuesto/<instance>/` | `_CRITERIO_FINANZAS.txt` |
| **Criterio CFO** · The finance area | Áurea | `/criterio-treasury:treasury-setup` | `.criterio/tesoreria/<instance>/` | `_CRITERIO_FINANZAS.txt` |
| **Criterio CLO** · Contracts and compliance | Fidel | `/criterio-legal:legal-setup` | `.criterio/legal/<instance>/` | `_CRITERIO_LEGAL.txt` |
| **Criterio CLO** · Contracts and compliance | Constanza | `/criterio-compliance:compliance-setup` | `.criterio/cumplimiento/<instance>/` | `_CRITERIO_LEGAL.txt` |
| **Criterio EA** · Executive office | Ofelia | `/criterio-assistant:ea-setup` | `.criterio/direccion/<instance>/` | `_CRITERIO_DIRECCION.txt` |
| **Criterio CCO** · The commercial area | Augusto | `/criterio-sales:sales-setup` | `.criterio/comercial/<instance>/` | `_CRITERIO_COMERCIAL.txt` |
| **Criterio CCO** · The commercial area | Valeria | `/criterio-revenue:revenue-setup` | `.criterio/ingresos/<instance>/` | `_CRITERIO_COMERCIAL.txt` |
| **Criterio CISO** · Information security | Alexis | `/criterio-security:security-setup` | `.criterio/seguridad/<instance>/` | `_CRITERIO_SEGURIDAD.txt` |
| **Criterio CISO** · Information security | Guillermo | `/criterio-vulnerability:vuln-setup` | `.criterio/vulnerabilidades/<instance>/` | `_CRITERIO_SEGURIDAD.txt` |
| **Criterio CISO** · Information security | Amparo | `/criterio-resilience:resilience-setup` | `.criterio/resiliencia/<instance>/` | `_CRITERIO_SEGURIDAD.txt` |
| **Criterio CHRO** · Talent | Norma | `/criterio-roles:roles-setup` | `.criterio/perfiles/<instance>/` | `_CRITERIO_TALENTO.txt` |
| **Criterio CHRO** · Talent | Cándido | `/criterio-talent:talent-setup` | `.criterio/seleccion/<instance>/` | `_CRITERIO_TALENTO.txt` |
| **Criterio CHRO** · Talent | Mercedes | `/criterio-payroll:payroll-setup` | `.criterio/nomina/<instance>/` | `_CRITERIO_TALENTO.txt` |
| **Criterio CAE** · Internal audit | Prudencia | `/criterio-audit-plan:plan-setup` | `.criterio/plan/<instance>/` | `_CRITERIO_AUDITORIA.txt` |
| **Criterio CAE** · Internal audit | Justo | `/criterio-audit-work:work-setup` | `.criterio/trabajos/<instance>/` | `_CRITERIO_AUDITORIA.txt` |
| **Criterio CAE** · Internal audit | Remedios | `/criterio-remediation:remediation-setup` | `.criterio/seguimiento/<instance>/` | `_CRITERIO_AUDITORIA.txt` |
| **Criterio CDO** · Data | Custodia | `/criterio-data-governance:governance-setup` | `.criterio/gobierno/<instance>/` | `_CRITERIO_DATOS.txt` |
| **Criterio CDO** · Data | Ariadna | `/criterio-data-quality:lineage-setup` | `.criterio/calidad/<instance>/` | `_CRITERIO_DATOS.txt` |
| **Criterio CRO** · Risk | Severo | `/criterio-risk-appetite:appetite-setup` | `.criterio/apetito/<instance>/` | `_CRITERIO_RIESGOS.txt` |
| **Criterio CRO** · Risk | Casandra | `/criterio-risk-events:events-setup` | `.criterio/eventos/<instance>/` | `_CRITERIO_RIESGOS.txt` |
| **Criterio CMO** · Marketing | Lucía | `/criterio-claims:claims-setup` | `.criterio/piezas/<instance>/` | `_CRITERIO_MERCADEO.txt` |
| **Criterio CMO** · Marketing | Próspero | `/criterio-campaigns:campaigns-setup` | `.criterio/campanas/<instance>/` | `_CRITERIO_MERCADEO.txt` |
| **Criterio CTO** · Technology | Fausto | `/criterio-changes:changes-setup` | `.criterio/cambios/<instance>/` | `_CRITERIO_TECNOLOGIA.txt` |
| **Criterio CTO** · Technology | Domingo | `/criterio-assets:assets-setup` | `.criterio/activos/<instance>/` | `_CRITERIO_TECNOLOGIA.txt` |
<!-- /servidor:familias -->

Each family explains in its own documentation what it has in the portal: the
[PMO](../../families/criterio-pmo/README.md#in-rostrum-the-portal-for-every-family), the
[CFO](../../families/criterio-cfo/README.md#in-rostrum-the-portal-for-every-family), the
[CLO](../../families/criterio-clo/README.md#in-rostrum-the-portal-for-every-family) and the
[EA](../../families/criterio-ea/README.md#in-rostrum-only-if-the-office-decides). **Ofelia's office is not on the
map by default**: `server-setup` names it among those not published, and it goes in only if its
configuration says so. The full guide, with
screenshots, is at [josenanez.com/agents/rostrum](https://www.josenanez.com/agents/rostrum).

## The first result

In the first fifteen minutes, after each family's setup, `server-setup` shows the map —every
agent, its entity or case, its documents folder with its `_CRITERIO_<QUÉ>.txt` marker if it
has one, and its state folder— and `server-start` puts the landing page in the
browser with every agent on the map: the PMO report, one door per family, what falls due across
all of them and the form to ask any of them a question.

---

## What a visitor sees

![The portal's home page](../../docs/img/portal/portada.png)

The home page answers first **what needs attention today**: what is already past its date, what
falls due in thirty days, open signals and unanswered questions. Then comes one card per family.
Inside the PMO the order is the usual one: **how everything is going, then the project that is
theirs, then the product they care about**.

The landing page also says **how old what you are looking at is**, which is precisely what nobody
knows when a PDF is forwarded to them. It is not recomputed when the page opens, and that is
declared rather than hidden.

> **The pages are in Spanish today.** `report.language` is declared in the
> configuration and not yet read — it is the open gap on this side of the plugin, and
> it is written down in [`DISENO.es.md`](../criterio-portfolio/DISENO.es.md) rather than
> quietly left out. The screenshots here come from the repository's
> [synthetic corpus](../../tests/criterio-portfolio/), as of 2026-09-30; "Banco del Ejemplo"
> is test material.

### 1 · PMO reports — how the portfolio is going

![The PMO report](../../docs/img/portal/informes-pmo.png)

What **only shows up looking at everything together**, and is therefore on no single
project's page: how many greens the evidence does not support, what has gone weeks
without a new document, and who sponsors more than one thing at a time.

That last one is not a finding on its own, and the page says so: it becomes one when
two of those projects compete for the same date or the same team, **and that is not in
the folder — the person knows it.**

### The committee gets its own view

![The decisions view](../../docs/img/portal/decisiones.png)

Not the previous one trimmed down: **a different object**. Only what exceeds the
authority of whoever manages each project, framed as a closed question, with its
figures and with **what it costs not to decide it**.

The difference matters. Hand a sponsor the filtered internal view and they do what
sponsors do: fix on one detail and derail the committee. Here each block is a decision
of theirs, and if there is none, it says so.

### 2 · Projects

![The project list](../../docs/img/portal/proyectos.png)

The list, **ordered by what most demands attention rather than by code**. Every row
carries what the project declares, what the evidence says, how long it has been silent,
and the product it belongs to.

![A project's report](../../docs/img/portal/proyecto.png)

And inside, the report: governance, plan, money, overdue milestones, overdue
commitments, and **what is not stated anywhere**. Every value with the citation of the
document it came from and its date, so it can be opened and verified.

At the very top, the link to the **product it came from**.

### 3 · Products

![The product list](../../docs/img/portal/productos.png)

A project ends; a product outlives every project that built it.

The list flags two things a normal portfolio report does not: when **more than one
committee is looking at the same product**, and when the status its projects declare
**is not supported by the evidence**. A product showing green with ten signals is
exactly the reading this portal exists to prevent.

Below, the projects that do not say which product they build. It is not their mistake
— some projects do not build a product — but until it is stated, their progress is
invisible from that side.

![A product's report](../../docs/img/portal/producto.png)

**Here is what no other page can say.** When a product is built by two projects
reporting to different committees, each committee sees its project and **none of them
sees the product**. From inside a project that cannot be detected, because from inside
one you do not see the other.

Three things follow, and they belong to this page alone:

- **No committee sees it whole**, with which one looks at which.
- **More than one sponsor answers for it**, so there is no single answer to whom it
  gets escalated.
- **The healthy project does not save the product**: it does not land until all of them
  land, so its status is the worst of them, not the average.

And what the page does **not** say, declared on the page itself: for this product there
is no adoption, revenue, production incident or satisfaction data. None of that is in
the project folder — it is operational data and it lives in another system.

### 4 · Each family

`/familia/<code>` —from `/familia/pmo` to `/familia/cto`— shows each agent in the family with **the latest its engine
wrote**: the scope —a month's close, a year's budget, the contracts, a compliance period—, how many
signals it left open and when it wrote them. Below, its reports, each one as the engine left it in
`reporte-<command>.md`. The portal does not rewrite or summarise them: it turns them into a page.

### 5 · The executive view

`/direccion` puts each area of the C-level in one row: its agents, its open signals, what is already
past its date, what falls due next and when it was calculated. Below, what falls due first in each
area. It is the executive committee's page —the C-level at the base, held up by its families— and it
prints on one sheet. It calculates nothing new: it counts what each agent's engine already left, and
each area leads to its executive summary. With `?l=en` it reads in English, for the board, and with
`?entidad=` it keeps one entity of the group.

`/entidades` lists each entity on the map with its country and the signals each area left on it: a
holding with banks and retailers in several countries sees in one table which areas each entity has,
and each entity leads to its executive view. `/cruces` lists every case that agents of two or more
families looked at —the contract the CLO watches and the CFO pays, the project the PMO follows and the
CFO budgets—: a case crosses when two families write the same code, and the portal does not guess by
resemblance.

### 6 · What falls due

`/vence` brings together in a single list everything pending that has a date, across every
family: the notice deadline of an auto-renewing contract, the compliance obligation due on the
5th, the close task without support, the auditor's request, the next committee. **Each engine
calculated its own** —it is in its `resultados.json`, under `vence`— and the table says when; the
portal only brings the lists together and sorts them by date.

### 7 · Your progress, on the phone

`/avance` is not a dashboard. At the top it carries **today's brief**: three cards to read on the
phone before walking into a committee —**what changed**, **what needs you** and **what comes
next**—, each with its figure and the link to the page behind it. Below, the detail: signals opened
and resolved month by month, what falls due, runs per week and each command's cost against the test
median. Every chart has its table. Rostrum recalculates nothing: it counts what the agents already
wrote.

**It installs as an app.** On the phone, open `/avance` and choose “Add to Home Screen”: it keeps the
Criterio icon and opens straight on the brief. It only reaches the phone from the organisation's
network or its VPN, with Rostrum running with `--abierto` behind its access control; nothing is
published outside. It carries no *service worker*, on purpose: it would keep copies of the data on
the phone.

### The case crosses families

`/caso/<code>` brings together everything the agents have done on a case. When the code is a PMO
project and Tomás found it with a different budget from its line's, Tomás's signal shows up on the
project's page. **That view does not exist anywhere else**, and it is why the portal is one and not
one per family.

---

## Asking an agent for something

The landing page has a form with a **"For whom"**: every agent and every entity on the map. **It
answers nobody on the spot**, and saying so is more honest than "we will be in touch shortly": it
writes the question into `<state>/peticiones/` of the chosen agent, and that agent takes it up
when it wakes.

| Subject | What the agent does |
|---|---|
| *Review a case against its documents* | It processes it from scratch, assuming nothing from its last report |
| *Explain where a figure came from* | It traces the figure to its document and cites it |
| *Something does not match what I know* | **Someone is saying which document is missing.** It is recorded with who said it and when; it is not written into the record |
| *Record a decision I made* | Acknowledges the decision —who, when, until when— and says which document formalises it. **It does not close any signal**: the decision sits next to the signal in *What drags on* and on the case, and the signal is resolved when the minutes or the approval reach its engine |

That last one is what turns the portal into more than a screen. The person who knows the sponsor
changed at the committee on the 11th, or that the amendment has been signed, is not going to go
and fix a document; they will tell whatever is in front of them, if what is in front of them
listens.

**An open request breaks the agent's silence** in its `*-wake`: it is the only thing that makes it
speak without being date arithmetic, because a person asked and is waiting. When it answers, it
marks it with what it answered in two or three sentences, and only then does it stop appearing.
**`/peticiones`** shows them all, open and answered, with that answer: whoever asked reads it in
the portal, without having been in the conversation where the agent answered it.

## Publishing it inside your organisation

There are two shapes and they are not equivalent. If you do not know which you want,
**start with the first**: it goes up in ten seconds, and with it running in your hands
the conversation with security is no longer asking permission for an idea.

**To look at it for a while.** Someone raises it, looks, and shuts it down. No
infrastructure to ask anyone for. What is lost: the sponsor has no link that works
tomorrow.

**Left running.** It lives on a machine of the organisation and the sponsor has a stable link. That is
where the value is, and also the conversation. `--abierto` makes it listen beyond the
machine, and the program warns you at startup. How to leave it running on a server —the code at a
path that does not change, systemd, launchd or Windows, the proxy and how to check it— is in
[Rostrum on a server](../../docs/rostrum-en-servidor.md).

**As a service of the organisation.** A container image for its cloud (Azure, AWS or Google Cloud) or its data
centre, with an unprivileged user, a read-only file system, `/salud` for the orchestrator and the data in a volume. It
does not open to the network without saying which access control sits in front. It is in
[the deployment](despliegue/README.md).

### What to ask for

| What is asked for | Why |
|---|---|
| A machine inside the network and a port | That is where it lives. **It does not need to reach the internet** |
| Publishing it behind the access control they already use | See below |
| That machine staying on | If it goes off, the link stops working. There is no high availability and none is needed: what it serves is produced again |

### What **not** to ask for

Usually half the conversation, so it is worth carrying written down: no database, no
service account with permissions, no certificate of its own, no internet access, and
nothing touching any of your documentation folders.

## Consumption

`/consumo` says how many tokens each family and each agent uses, command by command.

- **In this organisation**, only with a yes: `server-setup` asks and records it in the map
  (`mapa.py consumo --si`). It comes from the Claude Code sessions that ran in the working
  folder, on this machine. From each response it takes the usage, the command that asked for it,
  the date and the folder; **the text of the conversation is neither stored nor shown**. A
  session counts towards the last Criterio command asked for in it, until the next one, and its
  subagents with it. Cowork sessions run in the cloud and do not stay on the machine.
- **In the tests**, always: the median and maximum of each command in the published rounds, and
  what one pass through each agent's commands costs. `scripts/consumo_pruebas.py` in the
  repository writes it to `scripts/consumo-pruebas.json`; the verification fails if it does not
  match the evidence.
- **Efficiency**, always: each lever of each family, with its commands, what changed, what the
  command cost before (its median in the baseline), what it cost in the round that measured it,
  the drop and that round. It comes from `families/*/eficiencia.json` (decisions 0039 and 0041).

It was checked against what Claude Code reports about itself: in round 14 of the CFO, the 22
commands of Clara, Tomás and Áurea add up in `/consumo` to exactly the tokens `claude -p`
reported for each one.

## In Spanish or in English

All of Rostrum —the menu, the footer and every view— reads in Spanish or in English. The link in the
menu switches language; `?l=en` or `?l=es` works on any page, and the language stays for the next ones.
By default, the map's (`"language": "en"` in `.criterio/rostrum/config.json`); without it, English if
every agent writes in English (`report.language`), and Spanish otherwise.

What an agent or a person wrote —a report, a signal's text, a request— goes as it was written: it is
evidence, and it is not translated when served. On the English page it carries its language (`lang`),
so a screen reader reads it in its own voice. Rostrum's English texts are in
`scripts/rostrum-ingles.json`, and `tests/criterio-server/idioma_rostrum.py` walks the demo in English
and fails if one is left in Spanish.

## What it never does

- **It does not compute.** It serves what the agents already wrote to disk. Opening the page
  triggers no document processing, which is why two people see exactly the same thing.
- **It writes no record.** The only thing it creates is the request file, in the `peticiones/`
  folder of the agent it is for. **The write path to an agent's state does not exist in that
  program**, and the selftest checks it by comparing the record byte for byte before and after
  sending a request.
- **It does not serve what is not on the map**, nor any file in the state that is not a report.
- **It authenticates nobody, on purpose.** A server on the standard library is not going to
  authenticate better than the proxy your organisation already has, and promising it would is
  exactly what this plugin does not do. That is why it listens only on your machine unless you
  tell it otherwise, and when you do, it warns you.
- **It sends nothing.** No email, no notification. If something has to reach an inbox, today a
  person forwards it.

---

From here down is for whoever is going to publish it.

## The routes

| Route | What it is | For whom |
|---|---|---|
| `/` | The landing page: the agents on the map, one door per family and the form | Everyone |
| `/pmo` | How the portfolio is going, if the PMO is on the map | The PMO |
| `/decisiones` | What needs a decision | The committee and the sponsor |
| `/proyectos` | The project list | Everyone |
| `/p/<code>` | A project's report | Whoever manages it, and whoever asks |
| `/productos` | The product list | Whoever answers for a product |
| `/producto/<name>` | A product's report | Whoever answers for a product |
| `/familia/<code>` | A family: each agent with the latest it wrote and its reports | Whoever answers for that function |
| `/reporte/<area>/<instance>/<file>` | A report as the engine wrote it | Whoever answers for it |
| `/direccion` | Each area of the C-level in one row, on one printable page; `?l=en`, `?entidad=` | The executive committee and the board |
| `/entidades` | The entities and countries on the map, with each area's signals | The holding |
| `/cruces` | The cases two or more families looked at | The executive committee |
| `/vence` | Everything pending with a date, across every family | Management |
| `/cambios` | The signals that appeared and those resolved between two dates, across every family; `?desde=&hasta=` | The executive committee |
| `/insumos` | How old each agent's documents are, folder by folder, and how many arrived after its last run. No file names | Whoever answers for each area |
| `/buscar` | Search every report and the PMO report; `?q=` | Everyone |
| `/peticiones` | Every agent's requests, open and answered, with their answer | Whoever asked |
| `/avance` | Today's brief and the detail of your progress; installs on the phone | The C-level |
| `/salud` | Whether it answers, its version and how many agents it sees; no organisation data | The platform running it |
| `/consumo` | The tokens of each family and each agent: this organisation's, with a yes, and the tests' | Whoever pays for the usage |
| `/resumen/<familia>` | A family's executive summary, on one printable page | The president and the committee |
| `/corridas` | The history of **every agent**, and what is being carried | Everyone |
| `/corridas?agente=&que=&caso=` | One agent's, one command's or one case's; it is where the tree's branches lead | Whoever tests |
| `/agente/<area>` | What each agent does, function by function, how many times each ran, and its reports | Everyone |
| `/caso/<code>` | Everything the agents have done on a project, a product or a contract | The sponsor |
| `/arrastres` | Signals over several consecutive cut-offs that nobody has decided | The committee |
| `/corrida/<area>/<id>` | **A whole run, as the harness left it**: what the agent showed, with the figures it measured | Everyone |
| `/corrida/<area>/<case>/<id>` | The figures of a run recorded only by `corrida` | Everyone |
| `/historia/<code>` | Since when a case has been carrying each signal, and which was resolved | The PMO and the manager |
| `/corte?a=&b=` | What changed field by field between two PMO cut-offs | Whoever asks "since when" |
| `/estado.json` | How old each agent's output is and how many requests it has open | A mechanism, not a person |
| `/peticion` | `POST` · leaves a question for an agent | The landing page's form |

The PMO report's routes **redirect to the file** instead of serving it in its place: the pages
link to each other by file name, because they also have to work **opened from disk, zipped or
printed**. The server is a projection, not the owner.

`/estado.json` is the point through which a mechanism of your organisation can find out there is
something new. **Sending email on someone's behalf is a power this plugin will not have**, so that
step is taken by something of yours, not by the plugin.

**What it reads, it remembers for twenty seconds.** Every page walks the state of every agent on
the map —the home page, the menu and what needs attention read it on each visit—, and with twelve
families that is dozens of walks per page. Rostrum keeps what it read for a few seconds and a new
request clears it; `ROSTRUM_CACHE_SEGUNDOS` changes the window, and `0` turns it off. It remembers no
calculation: it remembers what was already on disk.

## The history, and why it is not deleted

### One portal for every family

No agent has a portal of its own. Each one writes its state where its configuration says, the map
finds it, and this same Rostrum serves it. Several portals would force a sponsor to know which one
to open, and that is no longer transparency: it is an internal directory.

Every run says whose it is and on which case. The tree on the left leads to each agent's, and
`/corridas` shows them all on a single timeline. When the same case appears in two states, the
longest streak is kept: a problem does not start over because someone else looks at it.

A real organisation produces reports, charts and documents every day, and that trail **is**
the project's memory. The portal showed only the present and overwrote itself: there was no
way to know what had been said before a decision, nor to present progress, nor to
understand where a project stands beyond today.

Three views, and all three read without writing:

- **`/corridas`** — what ran, how many documents had to be re-read, how long it took, how
  many findings, how many subagents it launched and how many at once — in red when it
  exceeded what the configuration allows —, and **how many more or fewer than last time**. Below, what is being
  carried: a signal that fired once is noise; one that has lasted several consecutive
  cut-offs is a decision nobody has taken.
- **`/historia/<code>`** — for one project, since when it has been carrying each signal and
  **which one was resolved, with the date**. That something got resolved is history too.
- **`/corte?a=&b=`** — what changed field by field between two cut-offs. It answers "since
  when" without anyone having to remember: three sponsors in eighteen months explains more
  than any root-cause analysis.

**Nothing is pruned, and nothing needs to be.** A snapshot of fifty projects weighs 112 KB,
and three years of weekly runs fit in 17 MB; with three hundred projects, in 100 MB. What
is not stored is the rendered report — it weighs seven times more — because it is produced
again when someone asks for it. Deleting the trail would delete the project's history, and
with it any tracking that holds up.

And there is a symmetry the product needs. Criterio demands that a PMO's declarations have
evidence. If the PMO's own report overwrites itself, **nobody can audit the PMO**. A run
history subjects the agent to its own rule.

All three pages say it in one line, and it is not boilerplate: this is the history of
**what the agent processed from the documents**, not of what happened, and not a judgement about
anyone.

## How it is verified

```
python3 scripts/servidor.py --selftest
python3 scripts/mapa.py --selftest
```

Standard library, nothing raised by hand. A server that exposes what several agents write has
**two ways to fail that are not visible on screen**, and those are the ones checked: serving a
file it should not —paths with `..`, absolute paths, a state file that is not a report, an entry
not on the map— and having a write path into an agent's state.

Also: that the PMO sections are the same as `informe.py`'s, that every declared route really
answers, that the landing page leads to every agent on the map, that a request reaches only the
chosen agent's state and that what falls due comes out sorted from each engine's lists. **How the
latest run went**, generated from the run itself:
[`tests/criterio-server/RESULTADOS.md`](../../tests/criterio-server/RESULTADOS.md) (Spanish).
Acceptance criteria in [ACCEPTANCE.md](ACCEPTANCE.md).

**Accessibility, WCAG 2.2 AA.** The tests above check, without a browser, what must not regress:

- the contrast of every text colour against every background;
- the border of form fields;
- that no text drops below 12 px;
- on every linked page: a single `h1`, the skip link, `main`, title and language;
- that the robots stop on their own in under five seconds.

The full walk, with Chromium, axe-core and the W3C validator (Nu Html Checker, needs Java), is
in [`tests/criterio-server/accesibilidad/`](../../tests/criterio-server/accesibilidad/).
`npm ci && npm run auditar` starts the demo —all twelve families— and walks every linked page at 1280,
768, 390 and 320 px, and validates its HTML; with `BASE=http://127.0.0.1:<port>` it walks a
Rostrum that is already running. It also checks the keyboard, the phone menu, the form and motion.

**Latest run, 2026-12-01: everything passes.** 470 pages of the demo, at the four widths, no axe or
W3C validator failure. It found two things, now fixed: on a phone, a long column label overflowed its
row in tables that stack, and that box could not be reached with the keyboard. What the audit cannot
tell —whether a blind person gets to what they need with a screen reader— is tested by hand, with the
tasks in [`LECTOR.md`](../../tests/criterio-server/accesibilidad/LECTOR.md).

## The menu, the agents' pages and the case pages

On the left of every page is the menu. It is ordered by what someone comes to do, and it grows
with the families without getting longer:

1. **Home** and **What falls due.** At the top, what needs attention today. The only number on the
   menu is the count of what is already past its date.
2. **The families.** One entry per family, with its acronym and its function, folded. Inside are
   its views (the PMO's four, or the family's latest), its agents and **Where it works**. The
   family of the page being viewed opens by itself, so with ten families the menu is still ten
   lines.
3. **The trail.** Every run, what is being carried and, if the PMO is there, what changed between
   two cut-offs.
4. **Ask an agent**, as a button, with the unanswered questions if there are any.

The home page follows the same logic: first the figures for what needs attention (what is overdue,
what falls due in thirty days, open signals, unanswered questions), then one card per family with
its agents and a single door, the family's. Each family has its page at `/familia/<sigla>`, the
PMO's too.

Above the menu sits the brand from [`docs/design.md`](../../docs/design.md): the symbol, «Criterio»
and the promise, *evidence before the decision*. Each family is presented the same way in the
menu, on its card and on its page: **Criterio CFO** with its function in words underneath, and no
colour of its own.

**Where it works.** Each family's page and each agent's page give, with the full path on the
machine where Rostrum runs, the root folder (the one holding `.criterio/`), the documents folder
with its `_CRITERIO_…` marker or a note that it is missing, the state folder and the
configuration. One click on a path selects all of it for copying. The map stores those paths
relative to the root so it never publishes anyone's folder; Rostrum completes them when serving.

`/agente/<area>` is each agent's catalogue: its functions grouped as its family declares them,
each command with a name that can be understood and the technical one beside it, how many times
it ran and when the last time was, and the reports its engine left. A command that has not run
shows zero: that it has not run is also a fact.

Runs are not recorded by the agent. They are recorded by the harness: every agent plugin carries
`hooks/hooks.json`, and Claude Code fires `rastro.py` when the person invokes a command and when
the agent finishes answering. The page of that run lands in
`<working folder>/.criterio/corridas/<area>/`, with the figures `corrida` measured embedded. The
agent cannot skip recording itself, because it is not the one recording.
