<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-pmo-oscuro.svg"><img src="../../docs/img/marca/en/criterio-pmo-claro.svg" alt="Criterio PMO · Project governance" height="48"></picture>

# criterio-pmo · the project governance family

**Three agents and a server, around a single data contract.** Each one extends a different
person in the chain — whoever defines the product, whoever runs the project, whoever
watches the portfolio — and each one leaves its result in the project record, where the others
start from.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Vera, Samuel, Alba and Rostrum](../../docs/img/en/robots.gif)

[Family video (MP4, 4:5)](../../docs/video/criterio-pmo-familia-en.mp4)

| | |
|---|---|
| **Scope** | The governance of a portfolio, of each project in it, and of each product those projects build |
| **Objective** | That declared and evidenced can be compared, every day and across the whole — which is what cannot be done today |
| **Made of** | [Vera](../../plugins/criterio-portfolio/README.md) · [Samuel](../../plugins/criterio-project/README.md) · [Alba](../../plugins/criterio-product/README.md) · [Rostrum](../../plugins/criterio-server/README.md) |
| **The support** | The framework that defines each role and what it costs an organisation today, with its source, year and sample: [`FUENTES.es.md`](FUENTES.es.md) (Spanish) |
| **State** | The three agents built and verified over a synthetic corpus. **Extraction over real documentation has not been tested** |
| **Approach** | Strategy and execution |
| **Commitment** | Generating, sharing and preserving knowledge is a professional obligation |
| **What it is not** | It does not replace your PMO or decide for it: it processes what your team has already written and says what does not hold up |
| **Licence** | [Apache 2.0](../../LICENSE) |
| **What comes next** | More capabilities to improve the workplace |

---

## What the family does

![The family: three agents, one data contract](../../docs/img/en/familia.png)

The capability has more than one agent because the organisation has more than one role.
They carry people's names because **they are capabilities that extend people**, and each
name's meaning points at what it does: **Vera** — from *verus*, the true — says what the
documents say rather than what gets reported; **Samuel** — from *shama*, "to hear" — remembers on
Friday what was said in the meeting; **Alba** — daybreak — works before the project
dawns.

**All three install today**, each with its own plugin, and they share the same data
contract. All three also carry the same debt, written on their own page: built and
verified over a synthetic corpus, **not yet tested against a real organisation's
documentation.**

**Samuel**, the project manager's agent, does not attend the meetings — the manager does. What it does is let the
manager arrive with the week prepared: the agenda built beforehand, the minutes drafted
afterwards, the plan current against the evidence, and the report ready except for one line.
Its central function is one no tool a project manager uses today performs: **the commitment
said and not kept.** Meetings are full of *"I'll have it by Friday"* and nobody records them.

**Alba** works before the project exists, and delivers the charter the project
is born from.

---

## How the three operate

![How the three agents operate](../../docs/img/en/flujo.png)

The order in time is what makes them a system rather than three tools. **Two closed loops, and neither goes through a shared database.** The charter comes down once,
and with it the record is born. The manager's record goes up published as one more document of
the project, and Vera reads it like everything else. The report goes out to the team, and from
the team a request comes back. And the loop at the top: Alba reads the project records to
confirm that whoever claims to be building her product actually is.

What is **not** in that picture matters as much as what is:

- **No arrow between two agents.** Every one of them passes through a document. Two agents
  talking directly are two agents you have to deploy together.
- **No arrow back from Rostrum into the record.** The server does not write.
- **No arrow that writes the declared status.** A person writes that, in all three places where
  it appears.

**And the people are in the same picture, at the bottom.** Each agent's input is produced by work its person cannot delegate.** Removing the person does
not leave the agent alone: it leaves it without food.

## The three agents and the single contract

Nothing talks to anything directly. **The project record is the only contract.**

![The single contract: who writes the record and who only publishes it](../../docs/img/en/contrato.png)

The Product Manager works before a plan exists: it does not write into the record, **it creates
it.** Its delivery closes with the charter, which is the record's birth certificate.

### The seven invariants

1. **Each agent leaves its result in the record, and the others start from it.**
2. **Rostrum, the server, does not write.**
3. **The source can change; the record cannot.** A new adapter fills the same fields.
4. **Declared and evidenced never merge**, whether they came from a file or a database.
5. **The model extracts, the code computes.**
6. **No agent writes the declaration.** A person writes the declared status.
7. **One record, one writer.** Two agents reading the same documents write two records, and
   they never merge. The difference between them is the finding.

The sixth is the easiest to break out of convenience and the one that takes the whole system
with it: if the agent declares, the comparison between declaration and evidence compares the
system against itself, and all of this becomes a generator of pretty reports. It is not a
documentation recommendation: it is a restriction of the write path, and it fails if attempted.

The seventh is the fourth one level up, and it appears the moment more than one agent looks at
the same project. The comfortable way out — one record and one owner — forces a bad choice in
both directions: if the manager owns it, the PMO cannot read for itself when it has doubts; if
the PMO owns it, it enters the critical path of seventy projects. Two records remove the
problem instead of arbitrating it, and **what was a write conflict becomes the signal.**

## What still belongs to the people

All three roles continue to exist in full. This extends capability; it does not replace
function. And the argument is not politeness, it is structural:

> **Each agent's input is produced by the non-delegable work of its person.**

The PM agent needs somebody to run the meeting, because that is where the minutes it feeds on
come from. The PMO agent needs somebody to chase what the report asks for, because if nobody
acts the next report says the same thing. The product agent needs somebody to talk to the
customer, because there is no synthesis without an interview.

Removing the person does not leave the agent alone: it leaves it without food. Each design
sheet documents what breaks first if you try, and in what order.

## The recommended folder structure

<!-- carpetas: generado por scripts/carpetas.py desde carpetas.json; no se edita a mano -->

Recommended, not required: the agents process the folder as it is, and the tests check it with four different layouts. With this structure every document lands in its place without the agent having to work it out.

One folder per project and one per product, each starting with its code: `PRY-101-digital-origination`, `PRD-301-qr-payments`.

**Each project**

| Folder | What goes in it |
|---|---|
| `00-gobierno/` | Charter, vendor contracts and the record the project manager publishes |
| `10-plan/` | Schedules and baselines, each version with its date in the name |
| `20-seguimiento/` | Status reports, deliverable acceptance receipts, vendor invoices, change requests and their approval |
| `30-reuniones/` | Minutes, committee records and meeting notes, with the date in the name |

**Each product**

| Folder | What goes in it |
|---|---|
| `00-definicion/` | Product definition and business case |
| `10-descubrimiento/` | Interviews, visits, tickets and customer notes |
| `20-metricas/` | Dashboards and series of the product metrics |
| `30-decisiones/` | Product committee records |

<!-- /carpetas -->

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the installation step by step](../../docs/instalacion.md).

**The family installs at once.** The `criterio-pmo` plugin brings its agents and Rostrum, and
`/criterio-pmo:pmo-setup` configures them in order, in a single conversation: what was already
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-pmo@criterio
/criterio-pmo:pmo-setup
```

After that, you ask each agent in your own words, without knowing what each command is called: `/criterio-portfolio:vera`, `/criterio-project:samuel`, `/criterio-product:alba`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

**If you only need one agent**, it installs on its own and its own setup is enough:

```
/plugin install criterio-portfolio@criterio       if you run the portfolio
/plugin install criterio-project@criterio         if you run a project
/plugin install criterio-product@criterio         if you define a product
```

**In Claude Cowork** — Customise → Explore plugins → Personal → **+** → Add marketplace from
GitHub → `josenanez/criterio`.

After installing, each agent has its own setup command that looks at your folders, asks a few
questions and produces a first result over your own documents. **Nobody edits a configuration
file by hand.**

And if you install more than one, they find each other: **there is nothing to connect.** Each one
starts from the record, which is a document in the project's folder.

## What each agent answers for, and where its detail lives

The four pieces, with the same for each one: what it answers for, what it never does, and where
all its detail lives. **Each agent's page reads on its own** — somebody can install one without
the others.

| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Vera** · the portfolio | The whole portfolio: consolidating, contrasting what is declared against the evidence, and building the committee pack | Does not declare any project's status, and does not prioritise demand | [criterio-portfolio](../../plugins/criterio-portfolio/README.md) · 17 commands, 10 skills | [results](../../tests/criterio-portfolio/RESULTADOS.md) |
| **Samuel** · one project | What the meeting leaves written: the commitment said and not kept, the plan against the evidence, and the report ready but for one line | Does not declare his project's status, and does not attend the meeting | [criterio-project](../../plugins/criterio-project/README.md) · 10 commands, 8 skills | [results](../../tests/criterio-project/RESULTADOS.md) |
| **Alba** · one product | What exists before the project: the definition against the evidence of demand, the requirement register, and the charter the record is born with | Does not decide what gets built, and does not talk to the customer | [criterio-product](../../plugins/criterio-product/README.md) · 12 commands, 12 skills | [results](../../tests/criterio-product/RESULTADOS.md) |
| **Rostrum** · the server | Publishing the report where the team will read it, and taking the request from whoever will not open a folder | **Never writes the record**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |

The family's 39 commands and Rostrum's 3, one by one —what each does and which skills it uses— are in the [command manual](../../docs/manual.md), and the answers to what people ask most, in the [FAQ](PREGUNTAS.md).

**The boundary is the same for all three, and it is not a recommendation: it is a restriction of
the write path.** None of them writes a project's declared status. A person writes that line,
and without it the comparison between declared and evidenced — which is what all of this lives
on — would be comparing the system against itself.

## In Rostrum, the portal for every family

Up to here the family's result is files on the machine of whoever ran the agents. **A sponsor
does not open a folder of files**: they open a link, or they open nothing. That is what
**Rostrum** is for: a plugin of its own, `criterio-server`, that serves the PMO together with the
other families.

**How the PMO enters the portal.** Each agent leaves its configuration when its setup runs:
`/criterio-portfolio:portfolio-setup` in `.criterio/portafolio/`, `/criterio-project:pm-setup` in
`.criterio/proyecto/<PRY>/` and `/criterio-product:product-setup` in `.criterio/producto/<PRD>/`,
with the root folder of its documents marked (`_CRITERIO_PORTAFOLIO.txt`, `_CRITERIO_PROYECTO.txt`,
`_CRITERIO_PRODUCTO.txt`). Then `/criterio-server:server-setup` finds those configurations, shows
them so you can say yes and saves the map; `/criterio-server:server-start` raises the portal. A
new project enters by running `server-setup` again.

**What the PMO has in Rostrum:**

| Where | What |
|---|---|
| Home | The **Criterio PMO** card: how many projects and products have a report, and the signals from Vera's last sweep with its date |
| Menu › PMO | The four views of Vera's report —how the portfolio is doing, what needs a decision, projects and products—, each agent's page and **Where it works** |
| What falls due | The next committee, next to the other families' due dates |
| `/caso/<PRY>` | Everything the agents did on a project, including what Tomás found in its budget |
| Where it works | The full path of the root folder, of the documents with their marker, of the state and of the configuration of Vera, Samuel and Alba |
| Ask an agent | The question goes to `peticiones/` of whoever you choose and is taken on their next run |

That is where what no other page can say lives: when a product is built by projects reporting
to different committees, each committee sees its project and **none of them sees the product**.
And *«this does not match what I know»* is the most valuable request in the system: it is a
person saying which document is missing.

**It authenticates nobody, and that is on purpose**: it is published behind the access control
the organisation already has. It never writes the record.

→ **[Rostrum: install, configure and use it with every family](https://www.josenanez.com/agents/rostrum)** ·
[its README, with the routes and what to ask your organisation for](../../plugins/criterio-server/README.md)

## How each one is configured and how often it runs

| | Vera | Samuel | Alba |
|---|---|---|---|
| **Installs as** | `criterio-portfolio` | `criterio-project` | `criterio-product` |
| **Instances** | One per PMO | **One per project** | **One per product** |
| **Configured with** | `/criterio-portfolio:portfolio-setup` | `/criterio-project:pm-setup` | `/criterio-product:product-setup` |
| **How long that takes** | Fifteen minutes | Ten | Ten |
| **What you have to tell it** | Where the documentation is, when the committee meets, who you are | Where your project is, when your meeting is, who you are | Where the definition is, who decides what gets built, who you are |
| **Where it lands** | A file of the person's, written by the command | Same | Same |
| **The one you put on a clock** | `/criterio-portfolio:portfolio-wake` | `/criterio-project:pm-wake` | `/criterio-product:product-wake` |
| **Cadence that makes sense** | Daily if the sweep is on; and the report with its lead time before the committee | Daily with the sweep, or the day before and the day after the meeting | **Weekly is enough** |
| **What wakes it besides the clock** | A request somebody left in Rostrum | New minutes in the folder | Something crossing a threshold on its own |

**Nobody edits a configuration file by hand.** It is a rule of all three setup commands, not a
courtesy: if changing a threshold means opening a JSON, the threshold stays as it shipped and
the configuration stops describing the organisation. You say it in the conversation and the
command rewrites it.

Each plugin ships its `scripts/config.example.json` so you can see the full shape without
installing anything.

### Why the three cadences are different

It is not a preference: **each agent measures against something else.**

- **Vera** measures against the folder. A new document can change a project's state today, so a
  daily sweep makes sense and the report is delivered ahead of the committee — so the PMO
  manager has time to react to what it finds, not to learn about it once it has been sent.
- **Samuel** measures against the meeting. His cycle is not the calendar: it is *before the
  meeting* and *after the meeting*, which is why `/criterio-project:pm-wake` checks which side you are on before
  offering anything.
- **Alba** measures against the passing of time, and that changes everything. Her thresholds are
  counted in months, so a daily run over a register that barely moves is noise with punctuality.
  **But she is the only one of the three whose findings appear with nobody doing anything**: the
  requirement that had gone fifty-nine days undecided reaches sixty, and nobody is going to open
  a session to ask whether that has happened yet.

### All three go quiet when there is nothing

It is the rule that decides whether an agent is still installed a month later. The three clock
commands return `quiet` when nothing is due, and with `quiet` the output is one line: what was
reviewed and when it comes back.

An agent that produces a report to say there is no news teaches you to ignore it, and the day
there is news nobody opens it.

### What is **not** scheduled

Worth saying here and not in a footnote: **none of the three is scheduled without a yes.** All three ship
the command a clock invokes, and the clock lives outside the plugin — a Claude Cowork scheduled
task, or the operating system's scheduler invoking Claude non-interactively. The family setup offers to set it up, once for all three, and creates it only with a yes (decision 0028); each clock command explains the rest.

And for it to run with nobody watching, two things are needed that do not depend on this
repository: **that the session can run without approving each step**, and **that the folder is
mounted when the clock fires.**

**If the organisation does not want unattended runs** — and in a bank that is a reasonable
answer — all three commands work run by hand, and the cadence still says what is due. What is
lost is that they warn you without anybody asking, which is exactly what is hardest to see by
hand.

## The family's tests

<!-- criterio:anonimato · generado por scripts/familias.py; no se edita a mano -->
Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /criterio:anonimato -->

**A single gate runs everything this repository verifies**, across the three agents at once:

```
python3 scripts/verificar.py
```

It is the equivalent of an integration test: it does not verify one agent, it verifies **that
the family is still a family.** What belongs to each agent — its arithmetic, its corpus, its
hand-written answers — is answered by its own page; here we verify what none of them can answer
alone:

| What is verified across the whole | Why it belongs to the family and not to one agent |
|---|---|
| That the documentation and the code say the same thing | A signal one agent computes and its skill does not explain breaks everyone's promise |
| That the marketplace and every plugin are complete | A plugin that installs without its README is an agent that arrives mute |
| **That the shared copies have not drifted apart** | The three share arithmetic by copy, not by import. Two copies that drift compute differently over the same documents, and nobody would know which to believe |
| That each agent has its test analysis and that it is linked | A result nobody can open is a result that does not exist |

**The whole run's result, generated from the run**, in
[`docs/pruebas.md`](../../docs/pruebas.md) — and with charts, to open in a browser, in
[`pruebas.html`](../../docs/pruebas.html).

**And each agent's, on its own page**, because each one answers for its own:
[Vera](../../tests/criterio-portfolio/RESULTADOS.md) ·
[Samuel](../../tests/criterio-project/RESULTADOS.md) ·
[Alba](../../tests/criterio-product/RESULTADOS.md).

Everything runs on the standard library with nothing installed. What each corpus proves and, in
the same detail, **what it does not**, in the three evidence pages under [`tests/`](../../tests/).

**The statistical analysis of the rounds with the agents** —precision, coverage and 95% margin
for each one, their round-by-round evolution, by industry, by alert type, and the defects with
their origin— in [`analisis/ANALISIS.md`](analisis/ANALISIS.md). It is generated by
[`scripts/analisis.py`](../../scripts/analisis.py) from [`tests/evidencias/`](../../tests/evidencias/)
with every round, and `verificar.py` checks that it says what the evidence says.

## The test industries

<!-- industrias: generado por scripts/industrias.py desde industrias.json; no se edita a mano -->

Tested in 8 South American industries, with 13 projects per industry in the latest round. The next ones come in two at a time, each with its own version and full round.

| Industry | Status | What it brings to the tests |
|---|---|---|
| Financial institutions · banks | Tested · rounds 1–11 | Deposit core, digital origination, cloud and Open Banking; transformation, architecture and risk committees |
| Financial institutions · credit unions | Tested · rounds 1–11 | Board of directors and credit committee; cooperative core, payroll loans and member contributions; urban and rural members |
| Retail | Tested · rounds 1–11 | Online store, loyalty and distribution centres; ERP integration and change freezes in peak season |
| Mining (gold and copper) | Tested · rounds 1–11 | Engineering, licences and permits, installation; plant shutdowns; engineering and installation vendors |
| Construction and infrastructure | Tested · rounds 11 | MS Project schedules, change orders, contractors, physical against financial progress |
| Oil & gas | Tested · rounds 11 | Capital megaprojects, contractors, permits and process safety |
| Telecommunications | Tested · rounds 12 | Many rollouts in parallel, vendors and permits: portfolio scale |
| Logistics | Tested · rounds 12 | Roll-outs across several sites while operations never stop |

<!-- /industrias -->

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.6.0 | Released | **Wider material**<br>· Fixes D058 to D060<br>· 20 projects per industry in the test material<br>· Industries from a single source | Verified by the 0.7.0 test |
| 0.7.0 | Released | **Microsoft Project schedules**<br>· Project XML as a schedule: tasks, milestones, baseline, progress, predecessors and resources; .mpp where Java and MPXJ are present<br>· The recommended folder structure<br>· The contrast between the manager's record and the PMO's, as the skill defines it<br>· The statistical analysis, regenerated with every test<br>· This roadmap, from a single source | 4 industries, 80 projects |
| 0.8.0 | Released | **Rostrum for every family, and the CFO and CLO families**<br>· Rostrum, a plugin of its own for every family, with a menu per family and a home that says what needs attention today, WCAG 2.2 AA checked with axe-core<br>· The root folder each agent searches for and, with permission, marks<br>· The CFO and CLO families, with the engine tested and a first round with the agent | Verified by the 0.9.0 test |
| 0.9.0 | Released | **Construction and infrastructure, and oil & gas**<br>· Two new industries, with their own projects, documents and situations | 6 industries |
| 1.0.0 | Released | **Telecommunications and logistics, and the schedule in Rostrum**<br>· Two new industries: portfolio scale and operations that never stop<br>· Rostrum: the Gantt of baseline against current, the milestones and the progress curve on every project page | The round with the agents on the two new industries, with all 38 commands; the six earlier ones, with their round 11 run. The Gantt and the curve, on the records of all 8 industries |
| 1.1.0 | Released | **The family at once, and each agent in words**<br>· The family installs with a single plugin, criterio-pmo, which brings its agents and Rostrum (decision 0026)<br>· Its setup configures them all in one conversation, without asking again what was already answered<br>· Each agent is asked in words, by name, and runs the command that does it (decision 0027) | The full verification; the choice of command, in the entry test |
| 1.2.0 | Released | **The clock, with a yes**<br>· At the end of the family setup, a single scheduled task that runs what is due today for each agent, on weekdays at 7:00 as a proposal (decision 0028)<br>· In Cowork, an app task; in Claude Code, the computer's scheduler; in both, only with an explicit yes<br>· The task only processes and writes to the state; it sends nothing | The full verification; the clock, in the version test |
| 1.3.0 | Released | **Faster and lighter**<br>· The clock by the short path: if nothing is due, the engine records the run in a single call (decision 0032)<br>· The reports that present what the engine already calculated run on a smaller model<br>· Rostrum says how many tokens each agent uses, command by command: this organisation's, only with a yes, and the tests' | The short-path clock, tested with the engine on the demo; the round with the agents, pending |
| 1.5.0 | Released | **Benefits and the AI-native SDLC chain**<br>· Vera compares every business case benefit with what was measured: overdue unmeasured and below target<br>· Alba follows each requirement's intent.md, spec.md and plan.md chain from Anthropic's AI-Native SDLC Playbook: spec with no intent, intent changed afterwards and build with no plan<br>· The benefits-check and intent-check commands, with their skills benefits-realization and intent-record | The engine against the known answers for PRY-003 and REQ-001, no errors; the round with the agents is pending |
| 1.6.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question<br>· The portfolio HTML report and the product report, in English | The engine in both languages over the full demo, with the same figures |
| Increment 11 | Next | **Claude Meetings**<br>· The transcript and notes of a Claude Meetings call, as one more set of minutes: Samuel checks every commitment made in it against its evidence<br>· It is built once Claude Meetings —in beta since 12 November 2026, for Google Meet and on the Team and Enterprise plans— can export the transcript, and it is tested on a real export | A round with Samuel on minutes taken from Claude Meetings transcripts |

<!-- /hoja de ruta -->

## The family's eighteen skills

Eighteen distinct skills across the three agents. **What they share are literal copies, not an imported module**: an installed plugin has to run on its own, and an `import` into the other one's path works here and fails on the machine of whoever installed it.

`scripts/sincronizar.py` copies them and `tests/coherencia.py` fails if they drift apart.

| Skill | Vera | Samuel | Alba |
|---|:--:|:--:|:--:|
| `assumption-tracking` | · | · | ● |
| `baseline-variance` | ● | ● | · |
| `commitment-tracking` | ● | ● | · |
| `demand-evidence` | · | · | ● |
| `discovery-synthesis` | · | · | ● |
| `document-intake` | ● | ● | ● |
| `governance-artifacts` | ● | ● | ● |
| `portfolio-health` | ● | · | · |
| `portfolio-history` | ● | · | · |
| `product-health` | · | · | ● |
| `product-metrics` | · | · | ● |
| `project-diagnosis` | ● | ● | · |
| `project-record` | ● | ● | ● |
| `raid-taxonomy` | ● | ● | ● |
| `regulatory-sweep` | · | · | ● |
| `requirement-record` | · | · | ● |
| `specification-draft` | · | · | ● |
| `vendor-control` | ● | ● | · |

## Status

**All three are built and can be installed today**, and all three carry the same debt, which is
better not hidden: **verified over a synthetic corpus, not tested against a real organisation's
documentation.**

| Agent | Installs as | The A and B tables of its design |
|---|---|---|
| **Vera** · PMO | `criterio-portfolio` · 17 commands, 10 skills | **no open rows** |
| **Samuel** · project | `criterio-project` · 10 commands, 8 skills | **no open rows** |
| **Alba** · product | `criterio-product` · 12 commands, 12 skills | **no open rows** |
| **Rostrum** · the server | `criterio-server` · 3 commands, for every family | — |

**None of the three design sheets has a row left in "missing" or "partial".** What remains
is not construction.

The document → model → record chain is tested in rounds with the agent: the three agents run
their 38 commands, in the order of a PMO, on the documentation of one organisation per industry,
and what they write is graded against a key they never see. Round 11 ran on six industries and 78
projects: Vera 381 of 381 alerts with none extra, Samuel and Alba at 100%. Its detail, in the
[statistical analysis](analisis/ANALISIS.md). What it does not test is a real organisation's
documentation.

The run that supports these states, with what it proves and what it does not, is in the three
evidence pages under [`tests/`](../../tests/) and the whole in
[`docs/pruebas.md`](../../docs/pruebas.md) — with charts, for a browser, in
[`pruebas.html`](../../docs/pruebas.html).

