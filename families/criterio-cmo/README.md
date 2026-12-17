<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-cmo-oscuro.svg"><img src="../../docs/img/marca/en/criterio-cmo-claro.svg" alt="Criterio CMO · Marketing" height="48"></picture>

# criterio-cmo · the marketing family

**Two agents and a portal, around their records.** Each extends a different person in the marketing office
—whoever answers for what the brand advertises and whoever answers for what is invested in campaigns— and
they share the entity's folder and advertising policy: each writes only its own record.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Criterio CMO](../../docs/img/en/cmo.png)

---

## What the family does

A piece reaches the street after passing through the agency, the marketing office and legal. What it says
binds whoever advertises it, and what is paid to place it in a medium is invoiced separately, against a
campaign. When a claim has nothing to back it or a campaign goes over budget, it is rarely bad faith: it is
substantiation nobody filed, an approval that came late or an invoice nobody matched with its order. Today
that cross-check is done by hand, piece by piece and invoice by invoice. The family calculates it, on the
ICC Advertising and Marketing Communications Code (F-01) and the MRC outcomes standards (F-02)
([decision 0036](../../docs/decisions/0036-la-familia-cmo.md)).

- **Lucía** puts each claim in a piece next to its substantiation and each promotion next to its terms,
  and says which piece went out without approval or without being identified as advertising and which
  contact base was used without consent.
- **Próspero** puts each campaign next to its budget, goal, end date and media invoices, and each report
  result next to the platform.

## What remains with people

Approving a piece, judging the creative, saying whether a claim is true, approving or extending a budget and
deciding which of two figures is right. The agents say what is missing and where; the decision is always
legal's, the marketing office's and that of whoever signs the report.

## The recommended folder structure

<!-- cmo:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name. Inside it, the advertising policy; the approved pieces with their register; the substantiation of the claims; each promotion's terms; the contact base register, and the marketing plan with the media invoices, the platform export and the results report.

```
mercadeo/
└── <entidad>/
    ├── 00-politica/
    ├── 10-piezas/
    ├── 20-soportes/
    ├── 30-promociones/
    ├── 40-bases/
    └── 50-campanas/
estado-mercadeo/
```

**`<entidad>/`** · What the marketing office keeps for the entity

| Folder | What goes in | Agent |
|---|---|---|
| `00-politica/` | The advertising and piece approval policy, with its tolerances; `tarifario` with the rates, costs and fees in force | Lucía, Próspero |
| `10-piezas/` | Each approved piece with its text and the piece register: its channel, publication date, approval and whether it is paid to an influencer; `precios-publicados` with what each piece publishes | Lucía |
| `20-soportes/` | The substantiation for each claim: studies, measurements, certificates and comparisons | Lucía |
| `30-promociones/` | Each promotion's terms, with its dates and its terms of how and where | Lucía |
| `40-bases/` | The contact base register: each base with its records, its marketing consent and its date. Never a person's data | Lucía |
| `50-campanas/` | The marketing plan with each campaign's budget, goal and base; the media invoices; the platform export and the results report, and the conversions with their campaign | Próspero, Lucía |

**`estado-mercadeo/`** · What Lucía and Próspero write: the configuration, each period's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /cmo:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the step-by-step installation](../../docs/instalacion.md).

**The family installs at once.** The `criterio-cmo` plugin brings its agents and Rostrum, and
`/criterio-cmo:cmo-setup` configures them in order, in a single conversation: what has already been
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cmo@criterio
/criterio-cmo:cmo-setup
```

Then you ask each agent in your own words, without knowing each command's name:
`/criterio-claims:lucia` and `/criterio-campaigns:prospero`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## What each agent answers for, and where its detail is

<!-- cmo:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Lucía** · what is advertised | Each approved piece against its substantiation, each promotion against its published terms and each contact base against its consent: a claim with no substantiation, a comparison with no source, a promotion with no dates or terms, a piece paid to an influencer not identified as advertising, a piece published without legal's approval and a base used without marketing consent | It does not approve a piece, judge the creative, say whether a claim is true, process a person's data or connect to a platform | [criterio-claims](../../plugins/criterio-claims/README.md) · 9 commands, 4 skills | [results](../../tests/criterio-claims/RESULTADOS.md) |
| **Próspero** · what is invested | Each campaign's budget against the media invoiced and against its measured result: a campaign over budget, a media invoice with no campaign or order, a campaign with no goal or indicator, a reported result that does not match the platform and media invoiced after the end date | It does not approve a budget, judge a campaign, decide which figure is right or connect to an ad or analytics platform | [criterio-campaigns](../../plugins/criterio-campaigns/README.md) · 9 commands, 4 skills | [results](../../tests/criterio-campaigns/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cmo:familia-agentes -->

## How each one is configured and how often it runs

<!-- cmo:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Lucía | Próspero |
|---|---|---|
| **Installs as** | `criterio-claims` | `criterio-campaigns` |
| **Instances** | One per entity | One per entity |
| **Configured with** | `/criterio-claims:claims-setup` | `/criterio-campaigns:campaigns-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and its tax ID, country and the period | Entity and its tax ID, country, the period and the policy's two tolerances: over budget and between a result and the platform |
| **Where it lands** | `.criterio/piezas/<entity>/config.json`, written by the command | `.criterio/campanas/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-claims:claims-wake` | `/criterio-campaigns:campaigns-wake` |
| **What it does each day** | Decides whether the pieces need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet | Decides whether the campaigns need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /cmo:configuracion -->

**Nobody edits a configuration file by hand.** You say it in the conversation and the command rewrites it.
The tolerances, goals and who approves each piece come from the organisation's advertising policy.

## The family's tests

**A single gate runs everything this repository checks**, for all families at once:

```
python3 scripts/verificar.py
```

What belongs to the CMO is in [`tests/criterio-cmo/`](../../tests/criterio-cmo/): synthetic material with
a key the engine never sees and two control entities, where any signal is a failure. **One signal too
many counts the same as one too few.** What is planted and what the material does not test, in
[`EVIDENCIA.md`](../../tests/criterio-cmo/EVIDENCIA.md).

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.1.0 | Released | **Lucía and Próspero, built, with the engine tested**<br>· The commands, their four skills and the engine, with the eleven signals: Lucía's each claim against its substantiation, each promotion against its terms and each piece and base against its approval; Próspero's each campaign against its budget, invoice, goal and platform result<br>· The ICC Code (F-01), the MRC standards (F-02) and Colombia's Consumer Statute (F-10)<br>· Retail material in Colombia, banking in Peru and consumer goods in Mexico, with two control entities | The engine against the key of all the material, with no alarm on the controls |
| 0.2.0 | Released | **The round with the two agents**<br>· The rounds with Lucía and Próspero on all the material, with a key they never see | Each agent against the key, with the Wilson floor of decision 0020 |
| 1.0.0 | Released | **Stable, and the launch**<br>· Round 2 with both agents on expanded material: each seeded defect more than once<br>· Extraction graded record by record<br>· The launch: stable with round 2, it opens its 1.0.0 (decision 0021) | Round 2 in Colombia, Peru and Mexico: 88 of 88 signals, 380 of 380 data items and no control with a signal |
| 1.1.0 | Released | **Chile**<br>· An entity in insurance in Chile, with every signal seeded, run by Lucía and Próspero | Round 3 in Chile: 22 of 22 signals and 76 of 76 data items |
| 1.2.0 | Released | **Panama**<br>· An entity in retail in Panama, with every signal seeded, run by Lucía and Próspero | Round 4 in Panama: 22 of 22 signals and 76 of 76 data items |
| 1.3.0 | Released | **Brazil, in Portuguese**<br>· A retail entity in Brazil, in Portuguese —piece register, marketing plan, media invoices, pieces and promotion rules—, with every signal seeded, run by Lucía and Próspero | Round 5 in Brazil, in Portuguese: 22 of 22 signals and 76 of 76 data items |
| 1.4.0 | Released | **Ecuador**<br>· A banking entity in Ecuador, with every signal seeded, run by Lucía and Próspero | Round 6 in Ecuador: 22 of 22 signals and 76 of 76 data items |
| 1.5.0 | Released | **Google Ads, Meta and LinkedIn**<br>· Google Ads, Meta and LinkedIn Campaign Manager performance exports, media purchase orders and uploaded audiences, from real exports<br>· Platform spend against the approved budget and against what was invoiced; an uploaded audience is checked for consent even if no campaign names it | Lucía and Próspero: all three platforms over their purchase order, invoiced amounts that differ from each platform and 1 audience without consent; exactly the analyst's key; José's test with synthesised real exports (2026-12-01) |
| 1.6.0 | Released | **More industries: telecommunications**<br>· Test material for telecommunications in Colombia, with their documents, figures and situations<br>· An operator's vocabulary in tables, documents and file names | Lucía and Próspero: 22 of 22 signals, none extra |
| 1.7.0 | Released | **Published prices**<br>· Lucía compares every rate, cost or fee a piece publishes with the rate sheet in force on the publication date<br>· The price-check command, with its pricing-disclosure skill | The engine against the key for the entities: 205 signals raised, none missed; the round with the agent is pending |
| 1.8.0 | Released | **Conversion attribution**<br>· Próspero attributes each conversion to a single campaign under the policy's rule —last or first touch— and flags a conversion two campaigns claim and one with no campaign from the plan<br>· The attribution-check command, with its attribution-record skill; campaigns-setup asks for the rule | The engine against the key of the material's entities, with seeded conversions; focused round with the agents |
| 1.9.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.0.0 | Released | **Canada and the first real packages**<br>· Canada and the United States join the country register<br>· The family processes real packages from 12 companies in 12 countries, produced from their own systems and anonymized by them | Real packages from 12 companies: 360 of 360 declared situations. Details in tests/evidencias/reales |
| 2.1.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· Scans and setups ask for the report in a single engine call (reporte --revisar) instead of computing and then reporting<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040) | The engine, against the family's material (evaluar.py); the new cost is measured in the next published round, against the baseline |
| Increment 15 | Next | **Each country's law**<br>· Law 2300 of 2023, what Law 1581 requires for marketing, and the advertising law of Mexico, Peru and Brazil, verified | Their material and their round |

<!-- /hoja de ruta -->

## The family's skills

<!-- cmo:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Six distinct skills across the two agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Lucía | Próspero |
|---|:--:|:--:|
| `attribution-record` | · | ● |
| `claim-record` | ● | · |
| `marketing-intake` | ● | ● |
| `marketing-policy` | ● | ● |
| `pricing-disclosure` | ● | · |
| `result-record` | · | ● |
<!-- /cmo:skills-familia -->

## Status

<!-- cmo:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Lucía** · What is advertised | `criterio-claims` · 9 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 7 · [results](../../tests/criterio-claims/RESULTADOS.md) |
| **Próspero** · What is invested | `criterio-campaigns` · 9 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 7 · [results](../../tests/criterio-campaigns/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /cmo:estado -->
