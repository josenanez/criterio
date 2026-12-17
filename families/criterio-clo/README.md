<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-clo-oscuro.svg"><img src="../../docs/img/marca/en/criterio-clo-claro.svg" alt="Criterio CLO · Contracts and compliance" height="48"></picture>

# criterio-clo · the legal area family

**Two agents and a portal, around their records.** Each one extends a different person in the
legal area — whoever handles the contracts and whoever answers for compliance — and each one
leaves its result in its record, where the other starts from.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Fidel, Constanza and Rostrum](../../docs/img/en/robots-clo.gif)

| | |
|---|---|
| **Scope** | The contracts, compliance and legal risk of an entity: what it signed against what is happening, and each obligation against its evidence |
| **Objective** | That a company knows what it signed, what falls due and what it committed to |
| **Made of** | [Fidel](../../plugins/criterio-legal/README.md) · [Constanza](../../plugins/criterio-compliance/README.md) · [Rostrum](../../plugins/criterio-server/README.md) |
| **The support** | The framework that defines each role and what it costs an organisation today, with its source, year and sample: [`FUENTES.es.md`](FUENTES.es.md) (Spanish) |
| **State** | Built and tested on synthetic material from five countries —Colombia, Ecuador, Peru, Chile and Mexico—: the engine, against the fifteen entities in the material; the agents, in [the rounds with the agent](../../tests/evidencias/familias/clo/RONDAS.md), the latest round 5, on Mexico. **Not yet tested on a specific organisation's documentation** |
| **Approach** | Contracts and compliance, with no legal opinion |
| **Commitment** | Generating, sharing and preserving knowledge is a professional obligation |
| **What it is not** | It does not replace the lawyer or the compliance officer, and does not decide for them: it processes what the organisation signed and what it committed to comply with, and says what falls due, what has no evidence and what does not tie out |
| **Licence** | [Apache 2.0](../../LICENSE) |
| **What comes next** | Brazil, in 1.0: [the roadmap](#roadmap) |

---

## What the family does

![The family: Fidel and Constanza, each with its records](../../docs/img/en/familia-clo.png)

The legal area has two roles that work on the same documents and answer for different
things, which is why the family has two agents. They carry a person's name because **they are
extended capabilities of people**, and what each name means points to what it does: **Fidel**
—from *fides*, the word given— makes sure what was signed is kept; **Constanza** —from
*constantia*— complies every day, not only on audit day.

**Fidel**, the contracts agent, puts what the company signed next to what is happening: the
contract register against its documents, expiries and renewal notices, each obligation with its
evidence, who signed with what authority, and what was paid against what was agreed and its
guarantees. What nobody does today and he does: **check every contract, not a sample, against
the signing-authority matrix**, and every payment against its contract's value and end date.

**Constanza**, the compliance agent, puts each of the organisation's obligations next to its
evidence: the matrix period by period, the obligations that come from contracts, the policies due
for review, the new regulations not yet assessed and the whistleblowing channel's deadlines. She
takes from Fidel's records the compliance obligations that contracts carry.

**Both install today**, each with its own plugin, and both carry the same debt, written on their
page: the engine is tested against synthetic material from four industries; **the engine and the agents' extraction are tested on synthetic material from four
countries; nothing has been tested yet on an organisation's documents.**

Countries: Colombia, Ecuador, Peru, Chile and Mexico. **No legal opinion**: neither of them interprets a clause,
rules on the validity of a contract or says what a regulation requires. What an obligation
requires is defined by the organisation in its matrix, citing its source.

---

## How the two operate

![How the two agents operate](../../docs/img/en/flujo-clo.png)

The language model (LLM) extracts; the code calculates; the decision —to renew, to terminate, how
a clause or a regulation is read— is always made by a person. **The engine processes the tables
directly** —the contract register, the payments, the matrices, the policy index, the regulatory
register and the case register—, and the agent takes to the record what only a written document
carries: each contract with its parties, value, dates, renewal, notice period, signatories,
amendments, guarantees and obligations; what the compliance report declares; the new regulations
in a bulletin.

**Automated**: they process the documents, calculate the signals and prepare each deliverable
without intervention. **Semi-automated** when a data point no document carries is missing —the
entity, the notice days, who decides to renew—: then they ask the person, say what they asked and
carry on with the answer.

## The two agents and their records

Nothing talks to anything directly. **Each agent writes its records, and the record is the
contract.**

![The contract: who writes each record and who only publishes it](../../docs/img/en/contrato-clo.png)

| Record | One per | What it holds | Who writes it |
|---|---|---|---|
| Contract record | Contract | Parties, value, dates, renewal, notice period, signatories, amendments, guarantees, the counterparty certificate, the obligations and the decision to renew or terminate | Fidel; the decision, the person who takes it |
| Period record | Entity and compliance period | What the period's report declares, the new regulations a bulletin or an email brings and the questions the person was asked | Constanza; the status, the compliance officer |

Every data point cites the document it comes from and its date. "Not found" is a valid answer.

### The seven invariants

1. **Each agent leaves its result in its record, and the other starts from it.** Constanza takes
   from Fidel's the compliance obligations of the contracts.
2. **Rostrum, the portal, does not write.** It serves what the engine already wrote and says so
   with its date; it recalculates nothing.
3. **Each contract has one place**, its folder in `contratos/`: Fidel processes it and Constanza
   takes from its record what concerns her, with no copies between folders.
4. **Declared and evidenced never merge.** They go in separate fields of the record.
5. **The model extracts, the code calculates.** Every amount, deadline, day or count in a report
   comes from `legal.py`; if the engine does not give it, it is not written.
6. **No agent declares or decides.** The compliance status is declared by the compliance officer;
   renewing or terminating is decided by a person, and Fidel records it when a document takes it.
7. **No legal opinion.** What an obligation requires is defined by the organisation in its matrix,
   with its source. No agent adds, removes or rewrites an obligation.

The sixth is the easiest to break for convenience and the one that takes the whole system with
it: if the agent declares compliance, the comparison between declared and evidenced compares the
system with itself. It is not a recommendation in the documentation: it is a restriction on the
write path.

## What still belongs to the people

Both roles continue to exist in full. This extends capability; it does not replace function. And
the argument is not politeness, it is structural:

> **Each agent's input is produced by the non-delegable work of its person.**

Fidel needs somebody to decide to renew or terminate and write it down, because a notice period
that passes with no decision is exactly what he flags; and the organisation to keep its
signing-authority matrix, because without it there is nothing to check a signature against.
Constanza needs the organisation to define its obligations with their source and owner, and
somebody to leave the evidence of each one, because without a matrix there is nothing to comply
with and without evidence there is nothing to contrast.

Removing the person does not leave the agent alone: it leaves it without input. **And neither of
them interprets a clause, drafts, negotiates, signs or answers a whistleblowing case.**

## The recommended folder structure

Recommended, not mandatory ([ADR 0007](../../docs/decisions/0007-estructura-recomendada.md)):
the agents process the folder as it is. `legal-setup` and `compliance-setup` compare what they
find with this structure and, on every run, say which file is out of place and where it would go;
they never create, move or rename anything in the organisation's documents. The numbering goes in
tens, as in the PMO and CFO families.

<!-- clo:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name. Inside it, what the organisation keeps for the whole entity, one folder per contract and one per compliance period.

```
legal/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-registro/
    ├── 20-politicas/
    ├── 30-normativa/
    ├── 40-canal/
    ├── 50-diligencia/
    ├── 60-procesos/
    ├── 70-societario/
    ├── contratos/<código>/
    │   ├── 10-contrato/
    │   ├── 20-garantias/
    │   ├── 30-contraparte/
    │   └── 40-ejecucion/
    └── cumplimiento-<AAAA-MM>/
        ├── 10-evidencias/
        └── 20-reportes/
estado-legal/
```

**`<entidad>/`** · What the organisation keeps for the whole entity

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The authority matrix —who signs what and up to what amount— and the compliance obligations matrix | Fidel, Constanza |
| `10-registro/` | The organisation's contract register and the ERP export of payments by contract, with the cut-off date in the name | Fidel |
| `20-politicas/` | The policy index with each version and next review, and every policy | Constanza |
| `30-normativa/` | The regulatory register, the bulletins and the impact assessment of every new rule | Constanza |
| `40-canal/` | The whistleblowing channel case log, with received and answered dates | Constanza |
| `50-diligencia/` | Due diligence: third parties with their risk, last update and sanctions screening, and unusual-transaction alerts | Constanza |
| `60-procesos/` | The register of court and administrative cases, or the export of the case-management software | Fidel |
| `70-societario/` | The board and shareholders' minutes book, with the bylaws' quorum and the registration of each reform | Fidel |

**`contratos/<código>/`** · One contract, with its code at the start of the folder name

| Folder | What goes in | Agent |
|---|---|---|
| `10-contrato/` | The signed contract and every amendment | Fidel |
| `20-garantias/` | The insurance policies and guarantees provided | Fidel |
| `30-contraparte/` | The counterparty's certificate of existence and representation and its documents | Fidel |
| `40-ejecucion/` | Delivery records, reports and the evidence of every obligation, with its id at the start of the name | Fidel, Constanza |

**`cumplimiento-<AAAA-MM>/`** · One compliance period

| Folder | What goes in | Agent |
|---|---|---|
| `10-evidencias/` | The evidence of every obligation in the period, with its id at the start of the name | Constanza |
| `20-reportes/` | The period's compliance report | Constanza |

**`estado-legal/`** · What Fidel and Constanza write: the configuration, each contract's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /clo:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the installation step by step](../../docs/instalacion.md).

**The family installs at once.** The `criterio-clo` plugin brings its agents and Rostrum, and
`/criterio-clo:clo-setup` configures them in order, in a single conversation: what was already
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-clo@criterio
/criterio-clo:clo-setup
```

After that, you ask each agent in your own words, without knowing what each command is called: `/criterio-legal:fidel`, `/criterio-compliance:constanza`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

**If you only need one agent**, it installs on its own and its own setup is enough:

```
/plugin install criterio-legal@criterio           if you handle the contracts
/plugin install criterio-compliance@criterio      if you answer for compliance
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

<!-- clo:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Fidel** · contracts | What was signed and on what terms: the contract register against its documents, expiries and renewal notices, obligations with their evidence, who signed with what authority, and what was paid against what was agreed and its guarantees | It does not interpret clauses, does not rule on a contract's validity and does not decide to renew or terminate | [criterio-legal](../../plugins/criterio-legal/README.md) · 11 commands, 7 skills | [results](../../tests/criterio-legal/RESULTADOS.md) |
| **Constanza** · compliance | The organisation's obligations matrix against its evidence, policy reviews, new rules with their assessment, the whistleblowing channel with its deadlines, and the compliance obligations that contracts carry | It does not define obligations, does not say what a regulation requires and does not process who reported | [criterio-compliance](../../plugins/criterio-compliance/README.md) · 10 commands, 7 skills | [results](../../tests/criterio-compliance/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /clo:familia-agentes -->

The commands, one by one —what each does and which skills it uses—, are in the
[command manual](../../docs/manual.md); their input, process and report, with the signals the
engine calculates, in the [family design](DISENO.md); and the answers to what people ask most, in
the [FAQ](PREGUNTAS.md).

## In Rostrum, the portal for every family

Up to here the family's result is files on the machine of whoever ran the agents. **A general
counsel does not open a folder of files**: they open a link, or they open nothing. That is what
**Rostrum** is for: a plugin of its own, `criterio-server`, that serves the CLO family together
with the other families, without the server knowing anything about contracts
([ADR 0010](../../docs/decisions/0010-rostrum-plugin-propio.md)).

**How the CLO family enters the portal.** `/criterio-legal:legal-setup` and
`/criterio-compliance:compliance-setup` leave their configuration in `.criterio/legal/<entidad>/`
and `.criterio/cumplimiento/<entidad>/`, with the entity's legal folder marked with
`_CRITERIO_LEGAL.txt`. Fidel and Constanza share the entity's state, and each one sees its own runs
and reports in the portal, not the other's. Then `/criterio-server:server-setup` finds both
configurations and adds them to the map, and `/criterio-server:server-start` raises the portal. A
new entity enters by running `server-setup` again.

**What the CLO family has in Rostrum:**

| Where | What |
|---|---|
| Home | The **Criterio CLO** card with Fidel and Constanza and their open signals |
| `/familia/clo` | The latest each one's engine wrote —the contracts, the compliance of a period—, with its signals in words and its reports exactly as the engine left them |
| What falls due | The notice period of an auto-renewing contract, the end of a deadline, the obligation that falls due, sorted with the other families' |
| `/caso/<CTR>` | Everything the agents did on a contract |
| Where it works | The full path of the root folder, of the entity's documents with their marker, of the state and of each configuration |
| Ask an agent | A question for Fidel or for Constanza, taken on their next run |

**It authenticates nobody, and that is on purpose**: it is published behind the access control
the organisation already has. It recalculates nothing and does not write the state. The pages
meet WCAG 2.2 level AA, checked with axe-core at four screen widths
(`tests/criterio-server/accesibilidad/`).

→ **[Rostrum: install, configure and use it with every family](https://www.josenanez.com/agents/rostrum)** ·
[its README, with the routes and what to ask your organisation for](../../plugins/criterio-server/README.md)

## How each one is configured and how often it runs

This is the table that answers three questions at once: **where each agent lands, what it needs
configured, and how often it makes sense for it to run.**

<!-- clo:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Fidel | Constanza |
|---|---|---|
| **Installs as** | `criterio-legal` | `criterio-compliance` |
| **Instances** | One per entity | One per entity |
| **Configured with** | `/criterio-legal:legal-setup` | `/criterio-compliance:compliance-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and NIT or RUC, country, the signing-authority matrix in `00-referencia/`, how many days ahead an expiry or a notice period is flagged, the maximum age of the counterparty's certificate, who decides to renew and whether the entity is public | Entity, country, the obligations matrix in `00-referencia/` in the defined model (F-01), the period, the channel's response deadline, the days to assess a new regulation and, if the organisation uses Fidel, where his records are |
| **Where it lands** | `.criterio/legal/<entity>/config.json`, written by the command | `.criterio/cumplimiento/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-legal:legal-wake` | `/criterio-compliance:compliance-wake` |
| **What it does each day** | Decides what is due: the expiries and notice periods entering the window, new documents and a weekly review | Decides what is due: obligations falling due within the window, new documents and a weekly review |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /clo:configuracion -->

**Nobody edits a configuration file by hand.** If changing a threshold means opening a JSON, the
threshold stays as it came and the configuration stops describing the organisation. You say it
in the conversation and the command rewrites it. Each plugin ships its
`scripts/config.example.json` so you can see the full shape without installing anything; the
notice days, the certificate's maximum age, the channel's deadline and the days to assess a
regulation are each organisation's configuration, not a standard.

### Why the two cadences are different

It is not a preference: **each agent measures against something else.**

- **Fidel** measures against the contracts' dates. A notice of non-renewal has a deadline, and
  after that day the contract renews on its own; that is why he runs when an expiry or a notice
  period enters the configured window, when a new document arrives, and once a week.
- **Constanza** measures against each obligation's frequency. What matters is the window in which
  the evidence has to appear; that is why she runs when an obligation falls due within the window,
  when a new document arrives, and once a week.

### Both go quiet when there is nothing

It is the rule that decides whether an agent is still installed a month later. The two clock
commands produce nothing when nothing is due, and then the output is one line: what was reviewed
and when it comes back. With an open question in Rostrum they never go quiet: they answer it
first.

An agent that produces a report to say there is no news teaches you to ignore it, and the day
there is news nobody opens it.

### What is **not** scheduled

**Neither of them is scheduled without a yes.** Both ship the command a clock invokes, and the clock lives
outside the plugin — a Claude Cowork scheduled task, or the operating system's scheduler invoking
Claude non-interactively. The family setup offers to set it up, once for all of them, and creates it only with a yes (decision 0028).

And for it to run with nobody watching, two things are needed that do not depend on this
repository: **that the session can run without approving each step**, and **that the folder is
mounted when the clock fires.** If the organisation does not want unattended runs —and with
contracts and whistleblowing cases that is a reasonable answer—, the commands work run by hand
and the cadence still says what is due.

## The family's tests

**A single gate runs everything this repository checks**, across every family at once:

```
python3 scripts/verificar.py
```

What belongs to the CLO family is in [`tests/criterio-clo/`](../../tests/criterio-clo/): synthetic
material per industry with a key the engine never sees, and one control entity per country with no
defects at all —and with the cases that look like one—, where any signal is a failure. Every
family signal is planted at least once. `evaluar.py` runs Fidel's engine and Constanza's and
compares every signal by its name and its key: **an extra one counts the same as a missing one.**

| What is checked across the family | Why it belongs to the family and not to one agent |
|---|---|
| That every planted signal is raised, and none in the controls | Fidel's signals and Constanza's come from the same engine and the same material |
| That a contract's compliance obligation matches the matrix | It is the border between the two: Fidel's contract brings it and Constanza's matrix meets it |
| **That the shared copies have not drifted apart** | `legal.py` and `legal-intake` travel copied in both plugins. Two copies that drift compute differently over the same documents, and nobody would know which to believe |
| That the design, the pages and the portal say what the sources say | The tables of agents, commands, signals, folders and skills come from `familia.json`, `carpetas.json` and `fuentes.json`; `scripts/familias.py --check` fails if a copy does not match |

**Each agent's result, generated from the run**, on its own page:
[Fidel](../../tests/criterio-legal/RESULTADOS.md) ·
[Constanza](../../tests/criterio-compliance/RESULTADOS.md) (Spanish). What is planted in each
entity and the signal it has to raise, in the same detail, **and what the material does not
test**, in [`EVIDENCIA.md`](../../tests/criterio-clo/EVIDENCIA.md) (Spanish). The whole set across
every family, in [`docs/pruebas.md`](../../docs/pruebas.md).

**The rounds with the agent.** Each country comes in with its round, on every entity of its material; the table of [the countries tested](#the-countries-tested) says when each one came in and what its entities gave. Every defect the rounds found is fixed and verified. Every output, its cost, its grading, the commands repeated after a defect was fixed and every defect with its origin and commit are in [the family's rounds](../../tests/evidencias/familias/clo/RONDAS.md). **The statistical analysis of the rounds** —coverage and precision of the signals, the data extracted and the 95% margin of each, their evolution round by round, by industry and country, each failure with the defect that explains it and its origin— in [`analisis/ANALISIS.md`](analisis/ANALISIS.md). [`scripts/analisis_familias.py`](../../scripts/analisis_familias.py) generates it from the round evidence, and `verificar.py` checks that it says what the evidence says.

<!-- países probados: generado por scripts/paises_probados.py desde la evidencia de las rondas; no se edita a mano -->
## The countries tested

12 countries, in the order they came in, with every entity of their material —one control, with no seeded defect, in each country—. The signals and fields are those of each entity's latest run with all its agents; the rounds also count the verifications. The entities, seeded defects and expected signals, in [`EVIDENCIA.md`](../../tests/criterio-clo/EVIDENCIA.md) (Spanish); every run with its cost and grade, in [the family's rounds](../../tests/evidencias/familias/clo/RONDAS.md).

| Country | Since | Material entities | Rounds | Signals | Fields | Public procurement |
|---|---|---|---|---:|---:|---|
| **Colombia** | round 1 | banking, retail, public entity, control | 1–3, 7, 18–19 | 11 of 11 | 151 of 152 | SECOP II · published within 3 business days · minimum guarantee of 10 % (F-03, F-04) |
| **Ecuador** | round 2 | cooperatives, mining, public entity, control | 2–3, 7, 18 | 14 of 14 | 416 of 418 | SOCE · COMPRASPÚBLICAS · minimum guarantee of 5 %, above the policy threshold (F-05) |
| **Peru** | round 4 | banking, mining, public entity, control | 4, 7 | 21 of 21 | 568 of 569 | SEACE · minimum guarantee of 10 % (F-06) |
| **Chile** | round 4 | retail, mining, public entity, control | 4, 7 | 21 of 21 | 548 of 548 | Mercado Público · published within 1 calendar days · minimum guarantee of 5 %, above the policy threshold (F-07, F-08) |
| **Mexico** | round 5 | banking, retail, public entity, control | 5, 7 | 23 of 23 | 547 of 548 | Compras MX · guarantee lodged within 10 calendar days (F-09) |
| **Brazil** | round 6 | banking, retail, public entity, control | 6–7 | 24 of 24 | 548 of 548 | PNCP · published within 20 business days (10 for direct awards) · guarantee up to 5 %, up to 10 % when justified (F-10) |
| **Argentina** | round 8 | banking, retail, public entity, oil-gas, control | 8, 17–18 | 27 of 27 | 548 of 548 | COMPR.AR · minimum guarantee of 10 % · guarantee lodged within 5 business days (F-11) |
| **Panama** | round 9 | banking, retail, public entity, control | 9 | 24 of 24 | 569 of 569 | PanamaCompra · guarantee required from 50 000 (F-12) |
| **Guatemala** | round 10 | banking, retail, public entity, telecomunicaciones, control | 10, 16, 20 | 32 of 32 | 684 of 684 | GUATECOMPRAS · minimum guarantee of 10 % (F-16) |
| **Costa Rica** | round 11 | banking, retail, public entity, salud, control | 11, 17 | 33 of 33 | 701 of 701 | SICOP · minimum guarantee of 5 % · guarantee up to 10 % (F-13) |
| **Honduras** | round 12 | banking, retail, public entity, construccion, control | 12, 17 | 32 of 32 | 701 of 701 | HonduCompras · minimum guarantee of 15 % (F-14) |
| **Paraguay** | round 13 | banking, retail, public entity, control | 13–15 | 23 of 23 | 552 of 552 | SICP · minimum guarantee of 5 % · guarantee up to 10 % (F-15) |
<!-- /países probados -->

Each entity carries its legal folder with six contracts —each with its amendment, its policy, the counterparty certificate and the evidence of its obligations— and three compliance periods; the public entity also carries each contract's publication record.

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.8.0 | Released | **Built, with the engine tested and a first round with the agent**<br>· Fidel and Constanza’s commands, their skills and the calculation engine<br>· Colombia and Ecuador, with no legal opinion: what an obligation requires is defined by the organisation in its matrix<br>· The root folder each agent searches for and, with permission, marks<br>· The family in Rostrum, with what falls due and where each agent works<br>· The first round with the agent: Fidel and Constanza on banking and the Colombian control, with the defects it found fixed | The engine, against 4 industries and 2 control entities; the agent, on banking and the Colombian control |
| 0.9.0 | Released | **The full round with the agent**<br>· Fidel and Constanza run their commands on the material of the four industries, as the PMO does in every round<br>· What only each contract carries —parties, value, dates, renewal, notice period, signatories, amendments, guarantees and obligations—, extracted and graded against the key<br>· With a full round, the family is declared tested | 4 industries and 2 control entities, with the key the agent never sees |
| 0.11.0 | Released | **Peru and Chile**<br>· Material for banking, mining and control in Peru, and for retail, mining and control in Chile, with each country's tax ID<br>· An obligation tied to termination falls due on the current end date, the one in the latest amendment (CLO-10) | Round 4: Fidel and Constanza on the six entities of Peru and Chile, 37 of 37 signals, none extra and 812 of 813 data points; the one missed, fixed and verified |
| 0.12.0 | Released | **Mexico**<br>· Material for banking, retail and control in Mexico, with each counterparty's RFC<br>· The date of an obligation tied to termination is the latest amendment's: the skill says so and the engine checks it in the record (CLO-11) | Round 5: Fidel and Constanza on the three Mexican entities, 20 of 20 signals, none extra and 395 of 396 data points; the one missed, fixed and verified |
| 1.0.0 | Released | **Brazil**<br>· Its verified legal sources and its test material<br>· Documents in Portuguese: the engine processes them like those of the other countries | Round 6 with both agents in Brazil, with the documents in Portuguese: 20 of 20 signals, none extra, and 395 of 396 data points; the defect it found, in the harness, with its fix |
| 1.1.0 | Released | **Public contracts**<br>· The publication and guarantee rules of each registered country's public procurement law, each with its source: the deadline to publish the contract in the national system, the minimum performance guarantee —its cap, in Brazil— and its timely delivery, in Mexico<br>· One public test entity per country, with its publication records and its guarantee policies | Round 7 with Fidel on the six public entities, one per country: 19 of 19 signals, none extra, and 909 of 912 data items; the two defects it found, in the key and in the instructions, with their fix and their verification |
| 1.2.0 | Released | **Argentina, Panama, Guatemala and Costa Rica**<br>· Their entry in the country registry, with each counterparty's tax ID<br>· The publication and guarantee rule of the public procurement law of Argentina, Panama and Costa Rica, each with its source, and a public test entity in each<br>· Three test entities per country, one of them a control with no seeded defects | Rounds 8 to 11 with Fidel and Constanza, one per country |
| 1.3.0 | Released | **Honduras**<br>· Its entry in the country registry, with each counterparty's RTN<br>· The performance guarantee of the State Procurement Law, 15 % (Decree 74-2001, art. 100), and a public test entity<br>· Three test entities, one of them a control with no seeded defects | Round 12 with Fidel and Constanza |
| 1.4.0 | Released | **Paraguay**<br>· Its entry in the country registry, with each counterparty's RUC<br>· No public entity: the guarantee rule of the public procurement law is not among the verified sources<br>· Three test entities, one of them a control with no seeded defects | Round 13 with Fidel and Constanza |
| 1.5.0 | Released | **The family at once, and each agent in words**<br>· The family installs with a single plugin, criterio-clo, which brings its agents and Rostrum (decision 0026)<br>· Its setup configures them all in one conversation, without asking again what was already answered<br>· Each agent is asked in words, by name, and runs the command that does it (decision 0027) | The full verification; the choice of command, in the entry test |
| 1.6.0 | Released | **The clock, with a yes**<br>· At the end of the family setup, a single scheduled task that runs what is due today for each agent, on weekdays at 7:00 as a proposal (decision 0028)<br>· In Cowork, an app task; in Claude Code, the computer's scheduler; in both, only with an explicit yes<br>· The task only processes and writes to the state; it sends nothing<br>· Each agent's clock command, correctly named on the family page: it said share-findings | The full verification; the clock, in the version test |
| 1.7.0 | Released | **Paraguay's public entity**<br>· The performance guarantee of its public procurement law, between 5% and 10% of the contract, from its verified source (F-15, Law 7021/2022, art. 71)<br>· A public test entity, with the guarantee seeded below the minimum and over the cap: the engine raises each signal, none extra<br>· The clock by the short path: if nothing is due, the engine records the run in a single call (decision 0032)<br>· The reports that present what the engine already calculated run on a smaller model<br>· Rostrum says how many tokens each agent uses, command by command: this organisation's, only with a yes, and the tests' | Round 14 with Fidel and Constanza on Paraguay's public entity: 3 of 3 signals and 156 of 156 data points, with its defect fixed and verified; and round 15 with both agents and all their commands on Paraguayan retail: 10 of 10 signals and 132 of 132 data points, and with nothing due each one's clock drops from about 300 thousand to 97 thousand tokens |
| 1.9.0 | Released | **Guatemala's public entity**<br>· The performance guarantee of its state procurement law, 10% of the contract and with no cap, from its verified source (F-16, Government Agreement 122-2016, art. 55)<br>· A public test entity, with the guarantee seeded below the minimum: the engine raises each signal, none extra<br>· The deadline to deliver the guarantee and to publish the contract on GUATECOMPRAS, once the day-counting rule and the law with its Decree 9-2015 amendments are among the verified sources | Round 16 with Fidel and Constanza on Guatemala's public entity: 2 of 2 signals, none extra, and 156 of 156 data points |
| 2.0.0 | Released | **More industries: oil and gas, healthcare and construction**<br>· Test material for oil and gas in Argentina, healthcare in Costa Rica and construction in Honduras, with their documents, figures and situations | Constanza and Fidel on the 3 entities: 10 of 10 signals in each, none extra |
| 2.1.0 | Released | **Due diligence, litigation and corporate books**<br>· Constanza reviews the due diligence of customers, suppliers and employees: each third party's update by risk, sanctions screening, approval of politically exposed persons and alerts with no action, against the deadlines the organisation sets under its country's rules<br>· Fidel watches court and administrative cases —each one's next step, the rating against the provision, and its lawyer— and board and shareholders' minutes against the bylaws' quorum and the registration of reforms<br>· The due-diligence, litigation-watch and board-minutes commands, with their skills aml-due-diligence, litigation-record and corporate-books | The engine against the key for all 51 entities: 332 signals raised, none extra and none missed; the round with the agents is pending |
| 2.2.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.3.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· Scans and setups ask for the report in a single engine call (reporte --revisar) instead of computing and then reporting<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040)<br>· Telecommunications: an operator in Guatemala | Round 20 on the Guatemalan operator: 10 of 10 signals, none extra; 5.19 M tokens for the full entity, against an 8.3 M baseline |

<!-- /hoja de ruta -->

## The family's thirteen skills

<!-- clo:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Thirteen distinct skills across the two agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Fidel | Constanza |
|---|:--:|:--:|
| `aml-due-diligence` | · | ● |
| `compliance-record` | · | ● |
| `contract-calendar` | ● | · |
| `contract-record` | ● | · |
| `corporate-books` | ● | · |
| `legal-intake` | ● | ● |
| `litigation-record` | ● | · |
| `obligations-matrix` | · | ● |
| `payments-guarantees` | ● | · |
| `policy-control` | · | ● |
| `regulatory-change` | · | ● |
| `signing-authority` | ● | · |
| `whistleblowing-channel` | · | ● |
<!-- /clo:skills-familia -->

## Status

**Both are built and can be installed today**, and both carry the same debt, which is better not
hidden: **the engine and the agents' extraction are tested on synthetic material, not on a real organisation's
documentation.**

<!-- clo:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Fidel** · Contracts | `criterio-legal` · 11 commands, 7 skills | The engine, tested; with the agent, every entitie in the material, up to round 20 · [results](../../tests/criterio-legal/RESULTADOS.md) |
| **Constanza** · Compliance | `criterio-compliance` · 10 commands, 7 skills | The engine, tested; with the agent, every entitie in the material, up to round 20 · [results](../../tests/criterio-compliance/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /clo:estado -->

The family was declared tested with the full round with the agent, and its evidence makes it
**stable**: each of its entities' most recent run has the floor of the 95% margin at 95% or more, for
signals and data, and no control raised a signal
([decision 0020](../../docs/decisions/0020-laboratorio-estable-y-diez-versiones.md); `scripts/calidad.py`
calculates it). Next comes Brazil, in 1.0; public contracts, with their own rules, come later. The decisions still open, in the [design](DISENO.md#open-decisions).
