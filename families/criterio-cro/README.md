<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-cro-oscuro.svg"><img src="../../docs/img/marca/en/criterio-cro-claro.svg" alt="Criterio CRO · Risk" height="48"></picture>

# criterio-cro · the risk family

**Two agents and a portal, around their records.** Each extends a different person in the risk office
—whoever answers for the appetite and its limits and whoever answers for the indicators and loss events—
and they share the entity's folder and appetite framework: each writes only its own record.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Criterio CRO](../../docs/img/en/cro.png)

---

## What the family does

The appetite framework says how much risk the board accepts, and the limits turn it into figures. Between
the statement and the risk committee there are many reports: each area's exposure, the indicators that warn
ahead and the loss event database. When a limit is breached without anyone dealing with it, it is rarely
because the data was missing: it is a report that came late, a warning with no action or an event that
repeats and is not in the register. Today that cross-check is done by hand, report by report. The family
calculates it, on the ISO 31000 process (F-01) and, in a supervised entity, its country's regulation
([decision 0035](../../docs/decisions/0035-la-familia-cro.md)).

- **Severo** puts each exposure the areas report next to its limit and its plan, and says which limit has
  no owner or is past its review, which high risk in the register has nothing to be measured against and
  whether the board reviewed the appetite statement on time.
- **Casandra** follows each key indicator to its threshold and each loss event to its record: the warning
  with no action, the unreported indicator, the incomplete or late event, the one that repeats and the one
  the register does not see.

## What remains with people

Setting the appetite, a limit or a threshold, approving a breach, accepting or rating a risk, closing an
event and calculating capital or expected loss. The agents say what is outside and where; the decision is
always the board's, the risk committee's and the areas'.

## The recommended folder structure

<!-- cro:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name. Inside it, the appetite framework with the risk register, the limits and the key indicators; the exposure the areas report with its action plans; the values and actions of the indicators; the loss event database, and the minutes of the risk committee and the board.

```
riesgos/
└── <entidad>/
    ├── 00-marco/
    ├── 10-exposicion/
    ├── 20-indicadores/
    ├── 30-eventos/
    ├── 40-actas/
    ├── 50-modelos/
    └── 60-autoevaluacion/
estado-riesgos/
```

**`<entidad>/`** · What the risk office keeps for the entity

| Folder | What goes in | Agent |
|---|---|---|
| `00-marco/` | The appetite statement, the operational risk policy with its deadlines, the second-line risk register, the framework's limits and the key indicators with their thresholds | Severo, Casandra |
| `10-exposicion/` | The exposure each area reports against each limit, by period, with its report date, and the action plans for breaches | Severo |
| `20-indicadores/` | Each key indicator's value by period and the actions agreed on those on alert | Casandra |
| `30-eventos/` | The loss event database export: each event with its dates, process, type, cause, amount and risk | Casandra |
| `40-actas/` | The minutes of the risk committee and the board, with the approved breaches, the statement's review and the actions on indicators | Severo, Casandra |
| `50-modelos/` | The model inventory —credit, fraud, generative AI— with its owner, risk and last validation | Severo |
| `60-autoevaluacion/` | The risk and control self-assessment: each control with its risk, rating and date | Casandra |

**`estado-riesgos/`** · What Severo and Casandra write: the configuration, each period's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /cro:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the step-by-step installation](../../docs/instalacion.md).

**The family installs at once.** The `criterio-cro` plugin brings its agents and Rostrum, and
`/criterio-cro:cro-setup` configures them in order, in a single conversation: what has already been
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cro@criterio
/criterio-cro:cro-setup
```

Then you ask each agent in your own words, without knowing each command's name:
`/criterio-risk-appetite:severo` and `/criterio-risk-events:casandra`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## What each agent answers for, and where its detail is

<!-- cro:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Severo** · risk appetite | The appetite statement against its limits and each limit against the exposure the areas report: a limit breached with no plan or approval, a late report, a limit with no owner or past its review, a high risk in the register with no limit or indicator and a statement the board has not reviewed within the framework's period | It does not set or change a limit, approve a breach, accept a risk, calculate capital or value at risk, or connect to a system | [criterio-risk-appetite](../../plugins/criterio-risk-appetite/README.md) · 9 commands, 4 skills | [results](../../tests/criterio-risk-appetite/RESULTADOS.md) |
| **Casandra** · indicators and events | The key risk indicators against their thresholds and the loss event database against its records: an indicator on alert with no action, one not reported, an event with no cause, amount or process, one registered late, one repeating in the same process and one missing from the risk register | It does not set a threshold, rate a risk, calculate expected loss or capital, close an event, or connect to a system | [criterio-risk-events](../../plugins/criterio-risk-events/README.md) · 9 commands, 4 skills | [results](../../tests/criterio-risk-events/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cro:familia-agentes -->

## How each one is configured and how often it runs

<!-- cro:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Severo | Casandra |
|---|---|---|
| **Installs as** | `criterio-risk-appetite` | `criterio-risk-events` |
| **Instances** | One per entity | One per entity |
| **Configured with** | `/criterio-risk-appetite:appetite-setup` | `/criterio-risk-events:events-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and its tax ID, country, the last closed period and the framework's deadlines: the days to report exposure and how often, in months, the board reviews the statement | Entity and its tax ID, country, the last closed period and the policy's deadlines: the days to register an event and the window in which two events count as repeated |
| **Where it lands** | `.criterio/apetito/<entity>/config.json`, written by the command | `.criterio/eventos/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-risk-appetite:appetite-wake` | `/criterio-risk-events:events-wake` |
| **What it does each day** | Decides whether the limits need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet | Decides whether the events need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /cro:configuracion -->

**Nobody edits a configuration file by hand.** You say it in the conversation and the command rewrites it.
The appetite, limits, thresholds and deadlines come from the organisation's appetite framework.

## The family's tests

**A single gate runs everything this repository checks**, for all families at once:

```
python3 scripts/verificar.py
```

What belongs to the CRO is in [`tests/criterio-cro/`](../../tests/criterio-cro/): synthetic material with
a key the engine never sees and two control entities, where any signal is a failure. **One signal too
many counts the same as one too few.** What is planted and what the material does not test, in
[`EVIDENCIA.md`](../../tests/criterio-cro/EVIDENCIA.md).

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.1.0 | Released | **Severo and Casandra, built, with the engine tested**<br>· The commands, their four skills and the engine, with the twelve signals: Severo's each exposure against its limit, the framework and the register's coverage; Casandra's each key indicator against its threshold and each loss event against its record<br>· ISO 31000 (F-01) and the regulation of Colombia (F-10), Peru (F-11) and Brazil (F-12)<br>· Banking, insurance and cooperative material in Colombia, Peru and Brazil, with two control entities | The engine against the key of all the material, with no alarm on the controls |
| 0.2.0 | Released | **The round with the two agents**<br>· The rounds with Severo and Casandra on all the material, with a key they never see | Each agent against the key, with the Wilson floor of decision 0020 |
| 1.0.0 | Released | **Stable, and the launch**<br>· Round 2 with both agents on expanded material: each seeded defect more than once<br>· Extraction graded record by record<br>· The launch: stable with round 2, it opens its 1.0.0 (decision 0021) | Round 2 in Colombia, Peru and Brazil: 80 of 80 signals, 91 of 91 data items and no control with a signal |
| 1.1.0 | Released | **Mexico**<br>· An entity in banking in Mexico, with every signal seeded, run by Severo and Casandra | Round 3 in Mexico: 23 of 23 signals and 17 of 17 data items |
| 1.2.0 | Released | **Ecuador**<br>· An entity in banking in Ecuador, with every signal seeded, run by Severo and Casandra | Round 4 in Ecuador: 23 of 23 signals and 17 of 17 data items |
| 1.3.0 | Released | **Chile and Panama**<br>· An insurance entity in Chile, with every signal seeded, run by Severo and Casandra<br>· A banking entity in Panama, with every signal seeded, run by Severo and Casandra | Round 5 in Chile and Panama: 46 of 46 signals and 34 of 34 data items |
| 1.4.0 | Released | **Energy**<br>· An energy entity in Chile, with every signal seeded, run by Severo and Casandra | Round 6 in Chile: 23 of 23 signals and 17 of 17 data items |
| 1.5.0 | Released | **A GRC tool's export**<br>· The risk register, the framework's limits, the exposure at two cut-offs, the action plans, the key risk indicator dashboard and the loss event base of a GRC tool, read without asking from the headers of a real export, with its title rows<br>· Severo raises the breach whose action plan is past its date without closing (breach_plan_overdue), dates a limit's review from its last one and counts the coverage the register names<br>· Casandra counts the registration deadline in business days with the country's holidays, and repetition in days, in the same process, for the same cause and the same Basel category, as the policy requires<br>· A single indicator dashboard serves as thresholds, values and actions; «no action required» is not an action, and an alert threshold equal to the limit is not an alert band | Severo and Casandra on a financial entity's export in Colombia: the foreign currency position breached with no plan, the vulnerabilities plan overdue, the limit not reviewed, the AI models risk with no limit or indicator, the indicator with no action, the two events registered late and the fraud repeated for the same cause; the same the analyst wrote before running; José's test with synthesised real exports (2026-12-03) |
| 1.6.0 | Released | **More industries: oil and gas and mining**<br>· Test material for oil and gas in Colombia and mining in Colombia, with their documents, figures and situations<br>· The risk policy in an oil company's and a mining company's vocabulary | Severo and Casandra on the 2 entities: 24 of 24 signals in each, none extra |
| 1.7.0 | Released | **A GRC export's quarters and currency**<br>· Indicators and exposure by quarter («2026-Q3» is September); an indicator is not missing for a period that has not closed<br>· The currency in a header («Monto pérdida (ARS)») and the Basel event type<br>· Limits and indicators in one catalog, and the exposure with its plans: a row with no plan is not a plan | Severo and Casandra on an Argentine bank's synthesised exports (RSA Archer): 8 of 8 signals, none extra, the same as the entity's key; José's test, phase 3 |
| 1.8.0 | Released | **Guatemala, Costa Rica, Paraguay and Honduras: the plan tied to its breach**<br>· Each plan tied to the breach it addresses by its cut-off date; the requirement's columns: riesgo_id, limite_id, kri_id, fecha_corte and monto_perdida_bruta | The four countries' regenerated phase-3 packages: 7 of 7 signals in each against the analyst's key, none extra, with point and comma decimals |
| 1.8.1 | Released | **Five countries' phase-3 packages, published**<br>· The packages of Argentina, Guatemala, Costa Rica, Paraguay and Honduras as test material, with each agent's configuration and records and the analyst's key | 7 of 7 signals in each of the five countries against the analyst's key written before running, none extra |
| 1.9.0 | Released | **The model inventory, AI included**<br>· Severo reviews the model inventory —credit, fraud, generative AI—: every production model with its owner, its validation within the deadline the policy sets for its risk, and validation independent of its developer<br>· The model-check command, with its model-inventory skill | The engine against the key for the entities: 289 signals raised, none missed; the round with the agent is pending |
| 2.0.0 | Released | **Self-assessment against loss events**<br>· Casandra matches the risk and control self-assessment with loss events: a control rated effective with losses after the rating, and a matrix risk with events nobody assessed<br>· The rcsa-check command, with its rcsa-record skill, and the 60-autoevaluacion folder | The engine against the key of the material's entities, with the seeded self-assessment; focused round with the agents |
| 2.1.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.2.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· Scans and setups ask for the report in a single engine call (reporte --revisar) instead of computing and then reporting<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040) | The engine, against the family's material (evaluar.py); the new cost is measured in the next published round, against the baseline |
| Increment 17 | Next | **COSO and the risk systems' exports**<br>· COSO ERM 2017 and the Financial Superintendency's Chapter XXXI, verified in their text<br>· The exports of other risk management tools, such as Archer or SAP GRC, with the headers of a real export | Each export processed against its key |

<!-- /hoja de ruta -->

## The family's skills

<!-- cro:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Six distinct skills across the two agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Severo | Casandra |
|---|:--:|:--:|
| `appetite-record` | ● | · |
| `kri-record` | · | ● |
| `model-inventory` | ● | · |
| `rcsa-record` | · | ● |
| `risk-intake` | ● | ● |
| `risk-policy` | ● | ● |
<!-- /cro:skills-familia -->

## Status

<!-- cro:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Severo** · Risk appetite | `criterio-risk-appetite` · 9 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 9 · [results](../../tests/criterio-risk-appetite/RESULTADOS.md) |
| **Casandra** · Indicators and events | `criterio-risk-events` · 9 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 9 · [results](../../tests/criterio-risk-events/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /cro:estado -->
