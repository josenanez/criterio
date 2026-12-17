<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-cto-oscuro.svg"><img src="../../docs/img/marca/en/criterio-cto-claro.svg" alt="Criterio CTO · Technology" height="48"></picture>

# criterio-cto · the technology family

**Two agents and a portal, around their records.** Each extends a different person in the technology office
—whoever answers for what reaches production and whoever answers for the assets and vendors— and they share the
entity's folder and technology policy: each writes only its own record.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Criterio CTO](../../docs/img/en/cto.png)

---

## What the family does

A change reaches production after passing through the team that builds it, the change board and whoever deploys
it. What breaks becomes an incident, and what is paid for technology is invoiced separately: the vendor, the
licence, the cloud. When a change arrives without approval or a vendor breaches without a deduction, it is rarely
bad faith: it is minutes nobody matched with the export, a deployment that was not registered or an invoice
nobody put next to the service level. Today that cross-check is done by hand, change by change and invoice by
invoice. The family calculates it, on ISO/IEC 20000-1 (F-01) and ISO/IEC 19770-1 (F-02)
([decision 0037](../../docs/decisions/0037-la-familia-cto.md)).

- **Fausto** puts each production change next to its approval and review, each deployment next to its change,
  each major incident next to its cause and each service next to its agreed level.
- **Domingo** puts each asset next to its owner and support, each licence next to its use, each vendor next to
  its service level and the cloud next to its budget.

## What remains with people

Approving a change, deciding an architecture, rating an incident, choosing a vendor, renewing or retiring an
asset and interpreting a contract. The agents say what is missing and where; the decision is always the change
board's, the architecture board's, the technology office's and legal's. **Security belongs to the CISO family.**

## The recommended folder structure

<!-- cto:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name. Inside it, the change and service level policy with the service catalogue; the changes, deployments and change board minutes; the incidents, problems and availability; the asset inventory and licences; the vendors' contracts, compliance and invoices, and the cloud bill and budget.

```
tecnologia/
└── <entidad>/
    ├── 00-politica/
    ├── 10-cambios/
    ├── 20-servicio/
    ├── 30-activos/
    ├── 40-proveedores/
    └── 50-nube/
estado-tecnologia/
```

**`<entidad>/`** · What the technology office keeps for the entity

| Folder | What goes in | Agent |
|---|---|---|
| `00-politica/` | The change and service level policy, with its deadlines and thresholds, and the service catalogue with each service's agreed level | Fausto, Domingo |
| `10-cambios/` | The change export from the service management tool, the production deployment log and the change board minutes | Fausto |
| `20-servicio/` | The incident and problem exports, and each service's availability in the period | Fausto |
| `30-activos/` | The asset inventory with its owner, environment and end of support; the purchased licences and their use, and the architecture board minutes with their exceptions | Domingo |
| `40-proveedores/` | Each vendor's service level contracts, the compliance it reports and its invoices; `planes-salida` with each critical vendor's exit plan and its last test | Domingo |
| `50-nube/` | The cloud bill by account and each account's budget | Domingo |

**`estado-tecnologia/`** · What Fausto and Domingo write: the configuration, each period's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /cto:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the step-by-step installation](../../docs/instalacion.md).

**The family installs at once.** The `criterio-cto` plugin brings its agents and Rostrum, and
`/criterio-cto:cto-setup` configures them in order, in a single conversation: what has already been
answered is not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-cto@criterio
/criterio-cto:cto-setup
```

Then you ask each agent in your own words, without knowing each command's name:
`/criterio-changes:fausto` and `/criterio-assets:domingo`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## What each agent answers for, and where its detail is

<!-- cto:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Fausto** · changes and service | Each production change against its approval and review, each deployment against its change, each major incident against its problem and each service against its agreed level: a change not approved or approved afterwards, an emergency change with no review, a deployment with no change, a failed change with no review, a major incident with no cause and a service below its level | It does not approve a change, decide an architecture, rate an incident or connect to a service management tool or a server | [criterio-changes](../../plugins/criterio-changes/README.md) · 9 commands, 4 skills | [results](../../tests/criterio-changes/RESULTADOS.md) |
| **Domingo** · assets and vendors | The asset inventory against its owners and the manufacturer's support, the licences against their use, each vendor against its service level and the cloud against its budget: an asset with no owner, one past its end of support with no approved exception, a licence shortfall and a surplus, a vendor breach with no credit on the invoice and a cloud bill above its budget | It does not choose a vendor, decide to renew or retire an asset, interpret a contract or connect to the cloud, an inventory tool or a server | [criterio-assets](../../plugins/criterio-assets/README.md) · 10 commands, 4 skills | [results](../../tests/criterio-assets/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /cto:familia-agentes -->

## How each one is configured and how often it runs

<!-- cto:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Fausto | Domingo |
|---|---|---|
| **Installs as** | `criterio-changes` | `criterio-assets` |
| **Instances** | One per entity | One per entity |
| **Configured with** | `/criterio-changes:changes-setup` | `/criterio-assets:assets-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and its tax ID, country, the period and the policy's deadlines: the days to review an emergency change and to register a major incident's problem | Entity and its tax ID, country, the period and the policy's thresholds: the share of unused licences it tolerates and the tolerance over the cloud budget |
| **Where it lands** | `.criterio/cambios/<entity>/config.json`, written by the command | `.criterio/activos/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-changes:changes-wake` | `/criterio-assets:assets-wake` |
| **What it does each day** | Decides whether the changes need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet | Decides whether the assets need processing —new documents or the weekly review— or a report with open signals, and runs it; if nothing is due, it stays quiet |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /cto:configuracion -->

**Nobody edits a configuration file by hand.** You say it in the conversation and the command rewrites it.
The deadlines, service levels and thresholds come from the organisation's technology policy.

## The family's tests

**A single gate runs everything this repository checks**, for all families at once:

```
python3 scripts/verificar.py
```

What belongs to the CMO is in [`tests/criterio-cto/`](../../tests/criterio-cto/): synthetic material with
a key the engine never sees and two control entities, where any signal is a failure. **One signal too
many counts the same as one too few.** What is planted and what the material does not test, in
[`EVIDENCIA.md`](../../tests/criterio-cto/EVIDENCIA.md).

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.1.0 | Released | **Fausto and Domingo, built, with the engine tested**<br>· The commands, their four skills and the engine, with the twelve signals: Fausto's each change against its approval and review, each major incident against its cause and each service against its level; Domingo's each asset against its owner and support, each licence against its use, each vendor against its level and the cloud against its budget<br>· ISO/IEC 20000-1 (F-01), ISO/IEC 19770-1 (F-02) and the Financial Superintendency's External Circular 005 of 2019 (F-10)<br>· Banking material in Colombia, retail in Mexico and technology in Chile, with two control entities and each defect planted more than once | The engine against the key of all the material, with no alarm on the controls |
| 0.2.0 | Released | **The round with the two agents**<br>· The rounds with Fausto and Domingo on all the material, with a key they never see | Round 1 in Colombia, Mexico and Chile: 96 of 96 signals, 264 of 267 data items and no control with a signal; the three missing items, corrected and verified (CTO-1) |
| 0.3.0 | Released | **Panama**<br>· An entity in banking in Panama, with every signal seeded, run by Fausto and Domingo | Round 2 in Panama: 24 of 24 signals and 61 of 61 data items |
| 0.4.0 | Released | **Brazil, in Portuguese**<br>· A banking entity in Brazil, in Portuguese —exports with Brazilian column names, minutes, policy and contracts—, with every signal seeded, run by Fausto and Domingo | Round 3 in Brazil, in Portuguese: 24 of 24 signals and 61 of 61 data items |
| 0.5.0 | Released | **Peru and Ecuador**<br>· A retail entity in Peru, with every signal seeded, run by Fausto and Domingo<br>· A technology entity in Ecuador, with every signal seeded, run by Fausto and Domingo | Round 4 in Peru and Ecuador: 48 of 48 signals and 122 of 122 data items |
| 0.6.0 | Released | **Telecommunications**<br>· A telecommunications entity in Mexico, with every signal seeded, run by Fausto and Domingo | Round 5 in Mexico: 24 of 24 signals and 61 of 61 data items |
| 0.7.0 | Released | **ServiceNow, Jira Service Management, Flexera and AWS billing**<br>· ServiceNow changes, incidents and CMDB, Jira Service Management changes, Flexera licence compliance and AWS billing (CUR), from real exports<br>· The approval the ITSM records, with who and when, counts as the change authority's<br>· Every file of a kind is read, not only the last; a multi-month export is assessed in its period | Fausto and Domingo on a quarter of ServiceNow and Jira: 10 November emergency changes without review, 3 licence shortfalls and 8 production assets out of support; exactly the analyst's key; José's test with synthesised real exports (2026-12-01) |
| 0.8.0 | Released | **More industries: oil and gas, the public sector, professional services, logistics and energy**<br>· Test material for oil and gas in Mexico, oil and gas in Brazil, the public sector in Colombia, professional services in Panama, logistics in Colombia and energy in Colombia, with their documents, figures and situations<br>· The Brazil material, in Portuguese | Fausto and Domingo on the 6 entities: 24 of 24 signals in each, none extra |
| 0.9.0 | Released | **More industries: construction and healthcare**<br>· Test material for a construction company in Colombia and a clinic in Panama, with their services, assets, software, suppliers and accounts | Domingo and Fausto on the 2 entities: 24 of 24 signals in each, none extra, and 61 of 61 fields |
| 1.0.0 | Released | **Recurring incidents and exit plans**<br>· Fausto flags the service that repeats incidents with no problem looking for the cause, from the number the policy sets<br>· Domingo checks that every critical vendor has its exit plan and has tested it within the policy's deadline<br>· The problem-check and exit-check commands, with their skills problem-record and exit-plan | The engine against the key for the entities: 419 signals raised, none missed; the round with the agents is pending |
| 1.1.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 1.2.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· Scans and setups ask for the report in a single engine call (reporte --revisar) instead of computing and then reporting<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040)<br>· Argentina and insurance: an insurer, with 36 planted signals | Round 11 on the Argentine insurer: 36 of 36 signals and 70 of 70 fields, none extra; 5.07 M tokens for the full entity, against a 7.7 M baseline |
| Increment 13 | Next | **Each country's standard and the full cloud**<br>· The ITIL 4 guidance, the COBIT 2019 objectives, the SBS rule and CMN Resolution 4,893, verified<br>· Azure and Google Cloud billing with its budget, from a real export | Each export processed against its key |

<!-- /hoja de ruta -->

## The family's skills

<!-- cto:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Six distinct skills across the two agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Fausto | Domingo |
|---|:--:|:--:|
| `change-record` | ● | · |
| `exit-plan` | · | ● |
| `problem-record` | ● | · |
| `technology-intake` | ● | ● |
| `technology-policy` | ● | ● |
| `vendor-record` | · | ● |
<!-- /cto:skills-familia -->

## Status

<!-- cto:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Fausto** · Changes and service | `criterio-changes` · 9 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 11 · [results](../../tests/criterio-changes/RESULTADOS.md) |
| **Domingo** · Assets and vendors | `criterio-assets` · 10 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 11 · [results](../../tests/criterio-assets/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /cto:estado -->
