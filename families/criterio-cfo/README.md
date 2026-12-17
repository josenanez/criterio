<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-cfo-oscuro.svg"><img src="../../docs/img/marca/en/criterio-cfo-claro.svg" alt="Criterio CFO · The finance area" height="48"></picture>

# criterio-cfo · the finance area family

**Every figure the CFO signs, backed by its evidence.** The family extends the CFO's office with
three agents and a portal, around their records. Each one extends a different person in the
finance area — whoever closes the books, whoever runs the budget and whoever looks after the
cash — and each one leaves its result in its record, where the others start from.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Clara, Tomás and Rostrum](../../docs/img/en/robots-cfo.gif)

| | |
|---|---|
| **Scope** | The finance area of an entity: the books against their supporting documents, the budget against its execution, and cash, payments and debt against their policy |
| **Objective** | That the close stops depending on someone remembering what is missing |
| **Made of** | [Clara](../../plugins/criterio-finance/README.md) · [Tomás](../../plugins/criterio-budget/README.md) · [Áurea](../../plugins/criterio-treasury/README.md) · [Rostrum](../../plugins/criterio-server/README.md) |
| **The support** | The framework that defines each role and what it costs an organisation today, with its source, year and sample: [`FUENTES.es.md`](FUENTES.es.md) (Spanish) |
| **State** | Built and tested on synthetic material from the countries in [the table of countries tested](#the-countries-tested): the engine, against every entity in the material; the three agents, in [the rounds with the agent](../../tests/evidencias/familias/cfo/RONDAS.md). **Not yet tested on a specific organisation's documentation** |
| **Approach** | Control and reporting |
| **Commitment** | Generating, sharing and preserving knowledge is a professional obligation |
| **What it is not** | It does not replace the controller, the financial planning team or treasury, and does not decide for them: it processes what the function already has and says what does not tie out |
| **Licence** | [Apache 2.0](../../LICENSE) |
| **What comes next** | [The roadmap](#roadmap) |

---

## What the family does

![The family: Clara, Tomás and Áurea, one record each](../../docs/img/en/familia-cfo.png)

The finance area has three roles that work on the same books and look at different things,
which is why the family has three agents. They carry a person's name because **they are extended
capabilities of people**, and what each name means points to what it does: **Clara** —from
*clarus*— makes sure the books say what the supporting documents say; **Tomás** —"the twin"— puts
the budget next to its twin, actual spend; **Áurea** —from *aureus*, "golden"— looks after the cash.

**Clara**, the controller's agent, prepares the monthly close: the checklist with its evidence,
bank and account reconciliations, every DIAN or SRI e-invoice against its entry, and the
auditor's package. What nobody does today and she does: **process every invoice of the period,
not a sample**, and every close task against its evidence.

**Tomás**, the financial planning (FP&A) agent, puts approved next to actual and committed,
forecasts the year-end with its stated assumption, matches each transfer with its minutes and
builds the committee material as a decision pack. He takes actuals from the same books Clara
closes, without copying them.

**Áurea**, the treasury agent, puts each account against its minimum and its projection, each
scheduled payment against who may approve it under the policy and the signing-authority matrix,
currency exposure against its limit, and each debt covenant —calculated from the books Clara
closes— against its limit. **She never moves money or logs into a bank portal**
([ADR 0016](../../docs/decisions/0016-tesoreria-tercer-agente-cfo.md)).

**Clara, Tomás and Áurea install today**, each with its own plugin, and all carry the same debt, written on their
page: the engine and the agents' extraction are tested on synthetic material from each country in the table of countries tested;
**nothing has been tested yet on an organisation's documents.**

The accounting framework each country adopted, with its source —in Mexico, IFRS or NIF depending on
the entity (F-20)—, and the electronic invoice of the DIAN, SRI, SUNAT, SII and SAT processed from
its official technical source.

---

## How they operate

![How the agents operate](../../docs/img/en/flujo-cfo.png)

The language model (LLM) extracts; the code calculates; the status of the close and of the
budget is always declared by a person. **The engine processes the tables directly** —the trial
balance, the ledger, the statements, the invoices, the budget—, and the agent takes to the record
only what a written document carries: what somebody declares, a request that arrived by email,
minutes ([ADR 0008](../../docs/decisions/0008-cfo-motor-procesa-tablas.md)).

**Automated**: they process the documents, calculate the signals and prepare each deliverable
without intervention. **Semi-automated** when a data point no document carries is missing —the
entity, the period, the threshold, who approves—: then they ask the person, say what they asked
and carry on with the answer.

## The agents and their records

Nothing talks to anything directly. **Each agent writes its record, and the record is the
contract.**

![The contract: who writes each record and who only publishes it](../../docs/img/en/contrato-cfo.png)

| Record | One per | What it holds | Who writes it |
|---|---|---|---|
| Close record | Entity and period | The checklist tasks with owner, date and evidence; each reconciliation with its open items; the e-invoices against their entries; the declared status of the close | Clara; the status, the controller in person |
| Budget record | Area or cost centre and year | Approved, actual and committed by account; the area's forecast; the transfers with their minutes; the declared status | Tomás; the status, the area's owner |

Every data point cites the document it comes from and its date. "Not found" is a valid answer.

### The seven invariants

1. **Each agent leaves its result in its record, and the others start from it.**
2. **Rostrum, the portal, does not write.** It serves what the engine already wrote and says so
   with its date; it recalculates nothing.
3. **Each document has one place.** The period's books live in `10-contabilidad/`: Clara closes
   them and Tomás takes actuals from there, with no copies between folders.
4. **Declared and evidenced never merge.** They go in separate fields of the record.
5. **The model extracts, the code calculates.** Every figure in a report comes from
   `finanzas.py`, with all its digits; if the engine does not give it, it is not written.
6. **No agent declares the status.** The close's is declared by the controller; each area's, by
   its owner.
7. **One writer per file.** The agent writes the record and the engine writes the results;
   neither writes the other's.

The sixth is the easiest to break for convenience and the one that takes the whole system with
it: if the agent declares the close, the comparison between declared and evidenced compares the
system with itself. It is not a recommendation in the documentation: it is a restriction on the
write path.

## What still belongs to the people

All three roles continue to exist in full. This extends capability; it does not replace function. And
the argument is not politeness, it is structural:

> **Each agent's input is produced by the non-delegable work of its person.**

Clara needs somebody to do the close tasks and leave their evidence, because without support
there is nothing to contrast, and the controller to declare the status, because that is the line
everything is compared against. Tomás needs each area to deliver its forecast and the committee
to write down its decision, because a transfer without minutes is exactly what he flags.

Removing the person does not leave the agent alone: it leaves it without input. **And none of
them posts an entry, approves a transfer, files a return or signs.**

## The recommended folder structure

Recommended, not mandatory ([ADR 0007](../../docs/decisions/0007-estructura-recomendada.md)):
the agents process the folder as it is. `finance-setup` and `budget-setup` compare what they find
with this structure and, on every run, say which file is out of place and where it would go; they
never create, move or rename anything in the organisation's documents. The numbering goes in
tens, as in the PMO family, in the order the close and the budget are worked.

<!-- cfo:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name: `900123456-entity-name`. Inside it, what the organisation provides once, one folder per accounting period and one per budget year.

```
finanzas/
└── <entidad>/
    ├── 00-referencia/
    ├── <AAAA-MM>/
    │   ├── 10-contabilidad/
    │   ├── 20-bancos/
    │   ├── 30-facturacion/
    │   ├── 40-soportes/
    │   ├── 50-auditoria/
    │   ├── 60-tesoreria/
    │   └── 70-operaciones/
    └── presupuesto-<AAAA>/
        ├── 10-aprobado/
        ├── 20-compromisos/
        ├── 30-proyecciones/
        ├── 40-actas/
        └── 50-inversion/
estado-finanzas/
```

**`<entidad>/`** · What the organisation provides once

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The chart of accounts with each account's nature, `checklist-cierre.xlsx` in the defined model, and the mapping of accounts to cost centres and budget lines; for Áurea, the treasury policy, the signing-authority matrix, the debt register and the covenants; for operational reconciliation, `responsables-cuentas` for suspense accounts and `tarifas-adquirentes` with the agreed fee. | Clara, Tomás, Áurea |

**`<AAAA-MM>/`** · One accounting period, numbered in the order the close is worked

| Folder | What goes in | Agent |
|---|---|---|
| `10-contabilidad/` | Trial balance and general ledger exported from the ERP, and `auxiliares/` with one file per account; budget execution comes from here too | Clara, Tomás |
| `20-bancos/` | One folder per account, `<bank>-<last 4 digits>`, with the statement and the book ledger | Clara, Áurea |
| `30-facturacion/` | `emitidas/` and `recibidas/`, with the DIAN (F-01), SRI (F-04), SUNAT (F-13), SII (F-16) or SAT (F-19) XML | Clara |
| `40-soportes/` | The evidence for each checklist task —minutes, emails, signed reconciliations—, with the task id at the start of the name | Clara |
| `50-auditoria/` | The auditor's `requerimientos/` (requests) and `respuestas/` (answers) | Clara |
| `60-tesoreria/` | The payment schedule with who approved each payment, and the cash flow projected to period end; `recaudo/` with payments received, their application, receivables at cut-off and collection actions | Áurea |
| `70-operaciones/` | `interfaces/<interface>/` with the core file and what was posted, by batch (ACH, clearing, ATMs, agents, cards); `adquirentes/<acquirer>/` with sales and settlement | Clara |

**`presupuesto-<AAAA>/`** · One budget year

| Folder | What goes in | Agent |
|---|---|---|
| `10-aprobado/` | The approved budget and every version, with its date in the name | Tomás |
| `20-compromisos/` | Purchase orders and commitments exported from the ERP, with the cut-off date in the name | Tomás |
| `30-proyecciones/` | Each area's forecast, one per area and date | Tomás |
| `40-actas/` | Minutes of the budget committee, of approvals and of transfers | Tomás |
| `50-inversion/` | The year's capex: each project with approved, spent and the minutes of any additional amount | Tomás |

**`estado-finanzas/`** · What Clara, Tomás and Áurea write: the configuration, the records, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /cfo:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the installation step by step](../../docs/instalacion.md).

**The family installs at once.** The `criterio-cfo` plugin brings its agents and Rostrum, and
`/criterio-cfo:cfo-setup` configures them in order, in a single conversation: what was already
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cfo@criterio
/criterio-cfo:cfo-setup
```

After that, you ask each agent in your own words, without knowing what each command is called: `/criterio-finance:clara`, `/criterio-budget:tomas`, `/criterio-treasury:aurea`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

**If you only need one agent**, it installs on its own and its own setup is enough:

```
/plugin install criterio-finance@criterio         if you close the books
/plugin install criterio-budget@criterio          if you run the budget
/plugin install criterio-treasury@criterio        if you run treasury
```

**In Claude Cowork** — Customise → Explore plugins → Personal → **+** → Add marketplace from
GitHub → `josenanez/criterio`.

After installing, each agent has its own setup command that looks at the folder, asks the
questions no document answers and produces a first result over your own documents. **Nobody
edits a configuration file by hand.**

And if you install both, they find each other: **there is nothing to connect.** They share the
entity's state, and each one writes only its own.

## What each agent answers for, and where its detail lives

The same for each piece: what it answers for, what it does not do, and where all its detail
lives. **Each agent page stands on its own** — somebody can install one without the other.

<!-- cfo:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Clara** · controller | The monthly close with its checklist and evidence, bank and account reconciliations, e-invoices against the books, and the auditor's package | It does not post entries, does not sign and does not declare the close status | [criterio-finance](../../plugins/criterio-finance/README.md) · 13 commands, 10 skills | [results](../../tests/criterio-finance/RESULTADOS.md) |
| **Tomás** · FP&A | The approved budget against actual and committed spend, the year-end forecast, budget transfers and the budget committee pack | It does not approve transfers, does not recommend the committee's decision and does not declare any area's status | [criterio-budget](../../plugins/criterio-budget/README.md) · 10 commands, 7 skills | [results](../../tests/criterio-budget/RESULTADOS.md) |
| **Áurea** · treasury | Cash against its minimum and projection, each scheduled payment against who may approve it, currency exposure against its limit, and debt against its maturity and its covenants | It does not move money, make payments or log into a bank portal, and it does not recommend an investment, a financing or a hedge | [criterio-treasury](../../plugins/criterio-treasury/README.md) · 9 commands, 5 skills | [results](../../tests/criterio-treasury/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cfo:familia-agentes -->

The commands, one by one —what each does and which skills it uses—, are in the
[command manual](../../docs/manual.md); their input, process and report, with the signals the
engine calculates, in the [family design](DISENO.md); and the answers to what people ask most, in
the [FAQ](PREGUNTAS.md).

## In Rostrum, the portal for every family

Up to here the family's result is files on the machine of whoever ran the agents. **A CFO does
not open a folder of files**: they open a link, or they open nothing. That is what **Rostrum** is
for: a plugin of its own, `criterio-server`, that serves the CFO family together with the other
families, without the server knowing anything about finance
([ADR 0010](../../docs/decisions/0010-rostrum-plugin-propio.md)).

**How the CFO family enters the portal.** `/criterio-finance:finance-setup` and
`/criterio-budget:budget-setup` and `/criterio-treasury:treasury-setup` leave their configuration in
`.criterio/finanzas/<entidad>/`, `.criterio/presupuesto/<entidad>/` and `.criterio/tesoreria/<entidad>/`,
with the entity's finance folder marked with `_CRITERIO_FINANZAS.txt`. The three share the entity's
state, and each one sees its own runs and reports in the portal, not the others'. Áurea's report,
with balances, is not published by default. Then `/criterio-server:server-setup` finds the
configurations and adds them to the map, and `/criterio-server:server-start` raises the portal. A
new entity enters by running `server-setup` again.

**What the CFO family has in Rostrum:**

| Where | What |
|---|---|
| Home | The **Criterio CFO** card with Clara, Tomás and Áurea and their open signals |
| `/familia/cfo` | The latest each one's engine wrote —the close of a month, the budget of a year, the treasury of a period—, with its signals in words and the calculation date, and its reports exactly as the engine left them |
| What falls due | The close tasks and the auditor's requests with a date, sorted with the other families' due dates |
| `/caso/<PRY>` | A budget signal on a PMO project appears on that project's page |
| Where it works | The full path of the root folder, of the entity's documents with their marker, of the state and of each configuration |
| Ask an agent | A question for Clara, Tomás or Áurea, taken on their next run |

**It authenticates nobody, and that is on purpose**: it is published behind the access control
the organisation already has. It recalculates nothing and does not write the state. The pages
meet WCAG 2.2 level AA, checked with axe-core at four screen widths
(`tests/criterio-server/accesibilidad/`).

→ **[Rostrum: install, configure and use it with every family](https://www.josenanez.com/agents/rostrum)** ·
[its README, with the routes and what to ask your organisation for](../../plugins/criterio-server/README.md)

## How each one is configured and how often it runs

This is the table that answers three questions at once: **where each agent lands, what it needs
configured, and how often it makes sense for it to run.**

<!-- cfo:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Clara | Tomás | Áurea |
|---|---|---|---|
| **Installs as** | `criterio-finance` | `criterio-budget` | `criterio-treasury` |
| **Instances** | One per entity | One per entity | One per entity |
| **Configured with** | `/criterio-finance:finance-setup` | `/criterio-budget:budget-setup` | `/criterio-treasury:treasury-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and NIT, RUC, RUT or RFC, country, IFRS group (F-05, F-06, F-15, F-18, F-20), ERP, currency, period, thresholds, who approves, chart of accounts | Entity, budget year, areas or cost centres with their owner, the approved version and its minutes, the mapping of accounts to budget lines (in `00-referencia/`), the variance thresholds and, if the organisation uses the PMO family, where its records are | Entity and period, the accounts in another currency, the thresholds for deviation, maturity and covenant margin, where the state is kept and the terms |
| **Where it lands** | `.criterio/finanzas/<entity>/config.json`, written by the command | `.criterio/presupuesto/<entity>/config.json`, written by the command | `.criterio/tesoreria/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-finance:finance-wake` | `/criterio-budget:budget-wake` | `/criterio-treasury:treasury-wake` |
| **What it does each day** | Decides what is due by cadence: daily during the close window, weekly outside it | Decides what is due by cadence: when a new period appears in `10-contabilidad/`, before each committee and once a week for commitments | Decides what is due: payments in the next five days, obligations entering their maturity window and a weekly review |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /cfo:configuracion -->

**Nobody edits a configuration file by hand.** If changing a threshold means opening a JSON, the
threshold stays as it came and the configuration stops describing the organisation. You say it
in the conversation and the command rewrites it. Each plugin ships its
`scripts/config.example.json` so you can see the full shape without installing anything; the
default thresholds are configuration, not a standard.

### Why the two cadences are different

It is not a preference: **each agent measures against something else.**

- **Clara** measures against the close window. While the close is open, an overdue task or a
  reconciliation not updated changes the status today, so she runs daily; outside the window,
  once a week is enough.
- **Tomás** measures against the books and the committee. His cycle is not the calendar: it is
  *when a new period arrives* in `10-contabilidad/` and *before each committee*, and once a week
  he reviews the commitments.

### Both go quiet when there is nothing

It is the rule that decides whether an agent is still installed a month later. The two clock
commands produce nothing when nothing is due, and then the output is one line: what was reviewed
and when it comes back. With an open question in Rostrum they never go quiet: they answer it
first.

An agent that produces a report to say there is no news teaches you to ignore it, and the day
there is news nobody opens it.

### What is **not** scheduled

**None of them is scheduled without a yes.** Each ships the command a clock invokes, and the clock lives
outside the plugin — a Claude Cowork scheduled task, or the operating system's scheduler invoking
Claude non-interactively. The family setup offers to set it up, once for all of them, and creates it only with a yes (decision 0028).

And for it to run with nobody watching, two things are needed that do not depend on this
repository: **that the session can run without approving each step**, and **that the folder is
mounted when the clock fires.** If the organisation does not want unattended runs —and in a
finance area that is a reasonable answer—, the commands work run by hand and the cadence
still says what is due.

## The family's tests

**A single gate runs everything this repository checks**, across every family at once:

```
python3 scripts/verificar.py
```

What belongs to the CFO family is in [`tests/criterio-cfo/`](../../tests/criterio-cfo/): synthetic
material per industry with a key the engine never sees, and one control entity per country with no
defects at all, where any signal is a failure. Every family signal is planted at least once.
`evaluar.py` runs the engine and compares every signal by its name and its key: **an extra one
counts the same as a missing one.**

| What is checked across the family | Why it belongs to the family and not to one agent |
|---|---|
| That every planted signal is raised, and none in the controls | Clara's signals and Tomás's come from the same engine and the same material |
| **That the shared copies have not drifted apart** | `finanzas.py` and `finance-intake` travel copied in all three plugins. Two copies that drift compute differently over the same documents, and nobody would know which to believe |
| That the design, the pages and the portal say what the sources say | The tables of agents, commands, signals, folders and skills come from `familia.json`, `carpetas.json` and `fuentes.json`; `scripts/familias.py --check` fails if a copy does not match |
| That every invoice field the engine processes is in its official source | A field that is not in the DIAN annex or the SRI technical sheet is not processed ([ADR 0006](../../docs/decisions/0006-scope-cfo.md), rule 2) |

**Each agent's result, generated from the run**, on its own page:
[Clara](../../tests/criterio-finance/RESULTADOS.md) ·
[Tomás](../../tests/criterio-budget/RESULTADOS.md) (Spanish). What is planted in each entity and
the signal it has to raise, in the same detail, **and what the material does not test**, in
[`EVIDENCIA.md`](../../tests/criterio-cfo/EVIDENCIA.md) (Spanish). The whole set across every
family, in [`docs/pruebas.md`](../../docs/pruebas.md).

**The rounds with the agent.** Each country comes in with its round, on every entity of its material; the table of [the countries tested](#the-countries-tested) says when each one came in and what its entities gave. Every defect the rounds found is fixed and verified. Every output, its cost, its grading, the commands repeated after a defect was fixed and every defect with its origin and commit are in [the family's rounds](../../tests/evidencias/familias/cfo/RONDAS.md). **The statistical analysis of the rounds** —coverage and precision of the signals, the data extracted and the 95% margin of each, their evolution round by round, by industry and country, each failure with the defect that explains it and its origin— in [`analisis/ANALISIS.md`](analisis/ANALISIS.md). [`scripts/analisis_familias.py`](../../scripts/analisis_familias.py) generates it from the round evidence, and `verificar.py` checks that it says what the evidence says.

<!-- países probados: generado por scripts/paises_probados.py desde la evidencia de las rondas; no se edita a mano -->
## The countries tested

12 countries, in the order they came in, with every entity of their material —one control, with no seeded defect, in each country—. The signals and fields are those of each entity's latest run with all its agents; the rounds also count the verifications. The entities, seeded defects and expected signals, in [`EVIDENCIA.md`](../../tests/criterio-cfo/EVIDENCIA.md) (Spanish); every run with its cost and grade, in [the family's rounds](../../tests/evidencias/familias/cfo/RONDAS.md).

| Country | Since | Material entities | Rounds | Signals | Fields | The invoice and its tax |
|---|---|---|---|---:|---:|---|
| **Colombia** | round 1 | banking, retail, control | 1–4, 18–21 | 35 of 35 | 24 of 24 | DIAN · IVA at 19 % (F-01) |
| **Ecuador** | round 2 | cooperatives, mining, control | 2, 4, 18 | 28 of 28 | 25 of 25 | SRI · IVA at 15 % (F-04) |
| **Peru** | round 3 | banking, mining, oil-gas, control | 3–4, 17–18 | 36 of 36 | 33 of 33 | SUNAT · IGV at 18 % (F-13) |
| **Chile** | round 5 | retail, mining, control | 5 | 26 of 26 | 24 of 24 | SII · IVA at 19 % (F-16) |
| **Mexico** | round 6 | banking, retail, control | 6, 14–15, 19 | 36 of 36 | 32 of 32 | SAT · IVA at 16 % (F-19) |
| **Brazil** | round 7 | retail, mining, control | 7 | 24 of 24 | 24 of 25 | SEFAZ · ICMS at 18 % (F-21, F-22) |
| **Argentina** | round 8 | retail, mining, construccion, oil-gas, control | 8, 16–17 | 52 of 52 | 41 of 41 | ARCA · IVA at 21 % (F-24, F-25) |
| **Panama** | round 9 | banking, retail, control | 9 | 27 of 27 | 24 of 24 | DGI · ITBMS at 7 % (F-27, F-28) |
| **Guatemala** | round 10 | retail, mining, servicios, control | 10, 16 | 35 of 35 | 33 of 33 | SAT · IVA at 12 % (F-30, F-31, F-32) |
| **Costa Rica** | round 11 | banking, retail, energia, seguros, control | 11, 17, 22 | 53 of 53 | 41 of 41 | Ministerio de Hacienda · IVA at 13 % (F-34, F-35) |
| **Honduras** | round 12 | banking, retail, control | 12 | 27 of 27 | 625 of 625 | SAR · ISV at 15 % (F-37, F-38) |
| **Paraguay** | round 13 | banking, retail, logistica, control | 13, 16 | 38 of 38 | 33 of 33 | DNIT · IVA at 10 % (F-40, F-41) |
<!-- /países probados -->

Each entity carries the close of a month, the year's budget and its treasury.

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.8.0 | Released | **Built, with the engine tested and a first round with the agent**<br>· Clara and Tomás’s commands, their skills and the calculation engine<br>· DIAN and SRI electronic invoicing, processed from its official technical source<br>· The root folder each agent searches for and, with permission, marks<br>· The family in Rostrum, with what falls due and where each agent works<br>· The first round with the agent: Clara and Tomás on banking and the Colombian control, with the defects it found fixed | The engine, against 4 industries and 2 control entities; the agent, on banking and the Colombian control |
| 0.9.0 | Released | **The full round with the agent**<br>· Clara and Tomás run their commands on the material of the four industries, as the PMO does in every round<br>· What only minutes, emails and auditor letters carry, extracted and graded against the key<br>· With a full round, the family is declared tested | 4 industries and 2 control entities, with the key the agent never sees |
| 0.10.0 | Released | **Áurea, Peru and the formats of a real finance function**<br>· Áurea, the third agent: cash, payments and debt against their policy<br>· Peru, with the SUNAT e-invoice reader built from its official guide<br>· The test material in Excel, Word and PDF, as a finance area holds it, and the bank statement in PDF processed by the engine | Round 4, complete: the three agents on the nine entities of Colombia, Ecuador and Peru, with the defects their rounds found fixed and verified |
| 0.11.0 | Released | **Chile**<br>· The reader for Chile's electronic invoice, the SII DTE (F-16), with the RUT and its check digit<br>· The 19% VAT (F-17) and the IFRS adopted by the Colegio de Contadores (F-18)<br>· Material for retail, mining and a control entity in Chile | Round 5: the three agents on the three Chilean entities, 26 of 26 signals, none extra and 24 of 24 data points |
| 0.12.0 | Released | **Mexico**<br>· The reader for the SAT's CFDI 4.0, from its filling guide (F-19), with the RFC<br>· The 16% VAT from the guide's catalogue and each entity's IFRS or NIF framework (F-20)<br>· Material for banking, retail and a control entity in Mexico | Round 6: the three agents on the three Mexican entities, 27 of 27 signals, none extra and 24 of 24 data points |
| 1.0.0 | Released | **Brazil**<br>· Its entry in the country registry, the reader for its electronic invoice and its verified sources<br>· Documents in Portuguese: the engine processes them like those of the other countries | Round 7 with the three agents in Brazil, with the documents in Portuguese: 24 of 24 signals, none extra, and 24 of 25 data points; the defect it found, in the key, with its fix |
| 1.1.0 | Released | **Argentina, Panama, Guatemala and Costa Rica**<br>· Their entry in the country registry, with their verified sources<br>· The readers for their electronic invoices: the ARCA voucher with its CAE, the DGI invoice with its CUFE, the SAT FEL with its authorization number and the Hacienda 4.4 voucher with its key<br>· Three test entities per country, one of them a control with no seeded defects | Rounds 8 to 11 with the three agents, one per country |
| 1.2.0 | Released | **Honduras**<br>· Its entry in the country registry, with its verified sources<br>· The invoice as a document, with no XML: the agent extracts the CAI, the authorized range, the issue deadline and the sequential number, and the engine validates them (decision 0024)<br>· A new signal: the received invoice outside its authorized range or issued after its deadline<br>· Three test entities, one of them a control with no seeded defects | Round 12 with the three agents |
| 1.3.0 | Released | **Paraguay**<br>· Its entry in the country registry, with its verified sources<br>· The reader for the SIFEN electronic document, from the DNIT technical manual 150 and its schema (F-40 and F-41), by its forty-four-position CDC, with VAT at any of its rates<br>· A received invoice issued before its timbrado took effect, which SIFEN rejects (validation 1103), in the signal for the invoice outside its authorization<br>· Three test entities, one of them a control with no seeded defects | Round 13 with the three agents |
| 1.4.0 | Released | **The family at once, and each agent in words**<br>· The family installs with a single plugin, criterio-cfo, which brings its agents and Rostrum (decision 0026)<br>· Its setup configures them all in one conversation, without asking again what was already answered<br>· Each agent is asked in words, by name, and runs the command that does it (decision 0027) | The full verification; the choice of command, in the entry test |
| 1.5.0 | Released | **The clock, with a yes**<br>· At the end of the family setup, a single scheduled task that runs what is due today for each agent, on weekdays at 7:00 as a proposal (decision 0028)<br>· In Cowork, an app task; in Claude Code, the computer's scheduler; in both, only with an explicit yes<br>· The task only processes and writes to the state; it sends nothing<br>· Each agent's clock command, correctly named on the family page: it said share-findings | The full verification; the clock, in the version test |
| 1.6.0 | Released | **Business Central exports**<br>· The general ledger and the trial balance as Microsoft Dynamics 365 Business Central exports them, recognised without asking: the field names of its tables, from its verified source (F-43)<br>· A Mexican test entity with its ledger and trial balance in that format, the trial balance without an opening balance: the engine raises each signal, none extra<br>· The clock by the short path: if nothing is due, the engine records the run in a single call (decision 0032)<br>· The reports that present what the engine already calculated run on a smaller model<br>· Rostrum says how many tokens each agent uses, command by command: this organisation's, only with a yes, and the tests' | Round 14 with Clara, Tomás and Áurea on the Business Central entity: 9 of 9 signals and 8 of 8 data points, without asking about any column; and round 15 on the same entity, with the short-path clock and the reports on the smaller model: the same 9 of 9 signals and 8 of 8 data points, 29% lower cost, and a day with nothing due from about 300 thousand to 98 thousand tokens per agent |
| 1.8.0 | Released | **Siigo, Alegra, SAP Business One and Odoo exports**<br>· The trial balance, ledger, chart of accounts, receivables and payables ageing and bank reconciliation of Siigo Nube, Alegra, SAP Business One and Odoo, read without asking from the headers of real exports, title rows included<br>· Clara raises a balance contrary to an account's nature —a bank or inventory with a credit balance— when the nature is the account's own, not its class's<br>· Tomás processes the budget execution report the ERP exports when there is no approved monthly version; Áurea gives the book cash position when the statement is missing<br>· Clara installs with no invoices to match; payables reconcile by magnitude; an unapproved recommended checklist raises no overdue tasks | Clara, Tomás and Áurea on the four ERPs: receivables and payables that do not tie to their subledger, the missing statement, the bank and inventory with credit balances in Siigo and Alegra, the ERP budget execution read line by line; what the analyst wrote before running; José's test with synthesised real exports (2026-12-01) |
| 1.9.0 | Released | **More industries: oil and gas, professional services, construction, logistics and energy**<br>· Test material for oil and gas in Argentina, oil and gas in Peru, professional services in Guatemala, construction in Argentina, logistics in Paraguay and energy in Costa Rica, with their documents, figures and situations | Áurea, Clara and Tomás on the 6 entities: every expected signal in each (14, 12, 11, 14, 10, 15), none extra |
| 2.0.0 | Released | **Operational reconciliation and collections: core interfaces, suspense accounts, acquirers and receivables**<br>· Clara reconciles every core interface against what was posted, batch by batch: ACH, clearing, ATMs, banking agents or the card switch<br>· Suspense and unapplied accounts, with every item's age and every account's owner<br>· Card and gateway sales against the acquirer's settlement and its agreed rate<br>· Áurea matches every payment received with its application, receivables by age with the policy's limit and overdue days, and every collection action with its promise and the contact limits the organisation sets<br>· The ops-reconcile, acquirer-check and collections-check commands, with their skills operational-reconciliation, suspense-accounts, acquirer-settlement, collection-record, receivables-aging and collection-management | The engine against the key for all 43 entities: 431 signals raised, none extra and none in the controls; the round with the agents is pending |
| 2.1.0 | Released | **The year's capex**<br>· Tomás compares each investment project's spend with the approved amount: overspend without minutes approving the difference, and spend with no approved amount<br>· The capex-check command, with its capex-record skill, and the budget's 50-inversion folder | The engine against the key of the material's entities, with seeded capex; focused round with the agents |
| 2.2.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.3.0 | Released | **English instructions as the single source**<br>· The 32 commands and the 20 own skills of Clara, Tomás and Áurea, in English as the single source; they answer in the person's language<br>· The sweeps, the setups and the treasury wake-up ask for the report in a single call | Round 21: banca in Spanish with the 26 commands of the three agents, banca with the session in English and the Colombian control, every expected signal and none extra; the entry test of the three, right |
| 2.4.0 | Released | **Help in both languages**<br>· The «/» menu describes each command of Clara, Tomás and Áurea in Spanish and in English<br>· The terms are shown and accepted in the person's language<br>· The instructions are in Spanish again: the agent replies and reports in the language of whoever writes to it | The 107 gates; CISO round 15 tested an English session on the Spanish instructions: 10 of 10 signals, none extra |
| 2.5.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040)<br>· Insurance: an insurer in Costa Rica | Round 22 on the Costa Rican insurer: 13 of 13 signals and 8 of 8 fields, none extra; 7.56 M tokens for the full entity, against a 12.4 M baseline |

<!-- /hoja de ruta -->

## The family's twenty skills

<!-- cfo:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Twenty distinct skills across the three agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Clara | Tomás | Áurea |
|---|:--:|:--:|:--:|
| `acquirer-settlement` | ● | · | · |
| `audit-support` | ● | · | · |
| `budget-record` | · | ● | · |
| `capex-record` | · | ● | · |
| `close-checklist` | ● | · | · |
| `close-record` | ● | · | · |
| `collection-management` | · | · | ● |
| `collection-record` | · | · | ● |
| `committee-pack` | · | ● | · |
| `einvoice-matching` | ● | · | · |
| `finance-intake` | ● | ● | ● |
| `forecast-method` | · | ● | · |
| `ledger-tieout` | ● | · | · |
| `operational-reconciliation` | ● | · | · |
| `receivables-aging` | · | · | ● |
| `reconciliation` | ● | · | · |
| `suspense-accounts` | ● | · | · |
| `transfer-control` | · | ● | · |
| `treasury-control` | · | · | ● |
| `variance-analysis` | · | ● | · |
<!-- /cfo:skills-familia -->

## Status

**All three are built and can be installed today**, and they carry the same debt, which is better not
hidden: **the engine and the agents' extraction are tested on synthetic material, not on a real organisation's
documentation.**

<!-- cfo:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Clara** · Controller | `criterio-finance` · 13 commands, 10 skills | The engine, tested; with the agent, every entitie in the material, up to round 22 · [results](../../tests/criterio-finance/RESULTADOS.md) |
| **Tomás** · FP&A | `criterio-budget` · 10 commands, 7 skills | The engine, tested; with the agent, every entitie in the material, up to round 22 · [results](../../tests/criterio-budget/RESULTADOS.md) |
| **Áurea** · Treasury | `criterio-treasury` · 9 commands, 5 skills | The engine, tested; with the agent, every entitie in the material, up to round 22 · [results](../../tests/criterio-treasury/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /cfo:estado -->

The family was declared tested with the full round with the agent, and its evidence makes it
**stable**: each of its entities' most recent run has the floor of the 95% margin at 95% or more, for
signals and data, and no control raised a signal
([decision 0020](../../docs/decisions/0020-laboratorio-estable-y-diez-versiones.md); `scripts/calidad.py`
calculates it). What comes next is in the [roadmap](#roadmap). The decisions still open, in the [design](DISENO.md#open-decisions).
