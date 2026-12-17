<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-chro-oscuro.svg"><img src="../../docs/img/marca/en/criterio-chro-claro.svg" alt="Criterio CHRO · Talent" height="48"></picture>

# criterio-chro · the talent family

**Two agents and a portal, around their records.** Each one extends a different person in people
management —whoever answers for job profiles and whoever answers for selection— and they share the
entity's folder and reference: each writes only its own record.

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Criterio CHRO](../../docs/img/en/chro.png)

| | |
|---|---|
| **Scope** | An entity's job profiles against the occupation in their standard —DANE's CUOC or O*NET—, against what the country's data law and the policy do not allow asking for, and against each other; every CV against its supporting documents, every candidate against the profile, the authorisation and retention of their data, and every vacancy against its deadline |
| **Goal** | That every profile rests on a standard and on its tasks, and that every candidate is looked at against the profile with the evidence they bring, without their name, photograph or age entering the analysis |
| **Made up of** | [Norma](../../plugins/criterio-roles/README.md) · [Cándido](../../plugins/criterio-talent/README.md) · [Rostrum](../../plugins/criterio-server/README.md) |
| **The backing** | The occupational standards, the regulation of AI in employment, each country's data law and what it costs an organisation today, with its source, year and sample: [`FUENTES.es.md`](FUENTES.es.md) |
| **Status** | Stable, launched in its version 1.0.0: the engine tested on all the material, with its key, its control entities and the bias test with candidate pairs, and rounds 3 and 4 with the two agents in Colombia, Mexico, Chile and Peru: 73 signals and 1,738 data items, with a floor of 95.0 % in the signals and 99.7 % in the data. **Not yet tested on a specific organisation's documentation** |
| **Approach** | Documents and exports, never systems or networks: no agent connects to an ATS or looks for people beyond what the organisation provides |
| **Commitment** | Creating, sharing and preserving knowledge is a professional duty |
| **What it is not** | It does not replace the person selecting or decide for anyone: it approves no profiles and rejects, discards, scores or ranks no candidates |
| **License** | [Apache 2.0](../../LICENSE) |
| **What comes next** | The round with the two agents on the rest of the material: [the roadmap](#roadmap) |

---

## What the family does

This family differs from the others in one point that governs the whole design: **it processes data about
people to decide about people**. In the European Union, an AI system that filters applications or
evaluates candidates is high-risk (Regulation (EU) 2024/1689, Annex III, point 4, F-04), and each country's
personal data law protects sensitive data and, in several, the right not to be subject to a solely automated
decision (F-10 to F-17). That is why **no decision about a person is taken by an agent**, and it is tested:
two candidates identical except for one protected attribute must give exactly the same result.

- **Norma** puts every job profile next to the occupation in its standard and its tasks, and says what it
  asks for that cannot be asked for.
- **Cándido** puts every claim in the CV next to its supporting document and every candidate next to the
  profile, requirement by requirement, in identifier order.

## What remains with people

Approving a profile, deciding who moves on in a process, contacting someone, keeping or deleting a
candidate's data and answering them. The agents say what is missing and where; the decision is always a
person's.

## The recommended folder structure

<!-- chro:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per entity, with its tax id at the start of the name. Inside it, the selection policy and the occupational standard, the job profiles, the vacancy register, one folder per candidate with their CV and supporting documents, the data-processing authorisations the ATS exports, and the payroll with its social security filing and provisions. Never a candidate's photograph, age or health as a requirement: the engine excludes them.

```
talento/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-perfiles/
    ├── 20-vacantes/
    ├── 30-candidatos/
    ├── 40-autorizaciones/
    ├── 50-ats/
    ├── 60-evaluacion/
    ├── 70-compensacion/
    ├── 80-nomina/
    └── 90-aportes/
estado-talento/
```

**`<entidad>/`** · What the organisation keeps for its selection and its job profiles

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The selection policy —the time to fill a vacancy, how long data is kept, who approves— and the official download of the occupational standard: the DANE CUOC occupational profiles workbook or the O*NET folder; and the overtime policy, if the organisation has limits lower than the law | Norma, Cándido, Mercedes |
| `10-perfiles/` | The job profiles and the duties manual, one per role, with its code or name in the file | Norma |
| `20-vacantes/` | The vacancy register: each one with its profile, its opening date and its closing date | Cándido |
| `30-candidatos/` | One folder per vacancy and, inside it, one per candidate with their identifier: the CV and its supporting documents —diplomas, degree certificates, certifications and employment certificates— | Cándido |
| `40-autorizaciones/` | The register of candidates' data-processing authorisations, with their date | Cándido |
| `50-ats/` | The export of the applicant tracking system (ATS) —each candidate with their vacancy, application and stage— and the internal talent base | Cándido |
| `60-evaluacion/` | What the organisation records while assessing: where each vacancy was posted, the interview guide and what was recorded for each candidate, tests, credential checks, references decisions and offers | Cándido |
| `70-compensacion/` | Each profile's salary band and each person's salary, by code | Norma, Cándido |
| `80-nomina/` | The employee master —salary, hours, start and leaving dates and pension system—, each period's payroll with its items, the time records and the benefit provisions at close, in Excel or CSV | Mercedes |
| `90-aportes/` | Each period's social security filing —PILA in Colombia, IESS in Ecuador, PLAME in Peru— with each employee's days and base | Mercedes |

**`estado-talento/`** · What Norma, Cándido and Mercedes write: the configuration, each period's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /chro:carpetas -->

A file without the expected format is not guessed at: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [step-by-step installation](../../docs/instalacion.md).

**The family installs in one go.** The `criterio-chro` plugin brings its agents and Rostrum, and
`/criterio-chro:chro-setup` configures them in order, in a single conversation: what has been answered is
not asked again.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-chro@criterio
/criterio-chro:chro-setup
```

Then each agent is asked in your own words, without knowing each command's name: `/criterio-roles:norma`
and `/criterio-talent:candido` ([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

## What each agent answers for, and where its detail is

<!-- chro:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Norma** · job profiles | Every job profile against the occupation in its standard —DANE's CUOC or O*NET—: the skills and knowledge it leaves out, the requirements with no task, what the country's law and the policy do not allow asking for, the level of education against the skill level, the profiles that overlap and the ones past their review | It does not approve a profile, set a salary or a position, assess a person or copy the text of a paid standard | [criterio-roles](../../plugins/criterio-roles/README.md) · 10 commands, 4 skills | [results](../../tests/criterio-roles/RESULTADOS.md) |
| **Cándido** · selection | Every CV against its supporting documents and every candidate against the profile, requirement by requirement and with its citation; the authorisation and retention of their data; every vacancy against its deadline, and the search the recruiter runs | It does not reject, discard, score or rank candidates by a number; it does not use anyone's photograph, age, sex, origin or health; it does not go into networks or look for people beyond what the organisation provides | [criterio-talent](../../plugins/criterio-talent/README.md) · 12 commands, 10 skills | [results](../../tests/criterio-talent/RESULTADOS.md) |
| **Mercedes** · payroll | The period's payroll against the country's law: the salary against the minimum, each contribution against its rate and base, the social security filing against the payroll, overtime against its limit and premium, and benefits against what has accrued and their deadline | It does not run or pay the payroll, correct an amount or submit a filing; it does not calculate with a rule not verified at its official source; it does not guess what a payroll item is: it asks | [criterio-payroll](../../plugins/criterio-payroll/README.md) · 9 commands, 6 skills | [results](../../tests/criterio-payroll/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /chro:familia-agentes -->

## How each one is configured and how often it runs

<!-- chro:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Norma | Cándido | Mercedes |
|---|---|---|---|
| **Installs as** | `criterio-roles` | `criterio-talent` | `criterio-payroll` |
| **Instances** | One per entity | One per entity | One per entity |
| **Configured with** | `/criterio-roles:roles-setup` | `/criterio-talent:talent-setup` | `/criterio-payroll:payroll-setup` |
| **How long that takes** | Fifteen minutes | Fifteen minutes | Fifteen minutes |
| **What you have to tell it** | Entity and its tax ID, country, the period, the occupational standard —CUOC or O*NET— and where its official download is in `00-referencia/`, with O*NET the importance threshold, how the organisation's levels of education map to ISCED, how often a profile is reviewed and what the policy forbids asking for | Entity and its tax ID, country, the period, the time to fill a vacancy and the days data is kept under the selection policy, the vacancy register in `20-vacantes/`, the authorisation register in `40-autorizaciones/` and the ATS export in `50-ats/` with its columns | Entity and its tax ID, country, the period, the employee master and the payroll in `80-nomina/` with their columns, what each payroll item is, the filing in `90-aportes/`, the provisions in `80-nomina/` and the policy's overtime limits |
| **Where it lands** | `.criterio/perfiles/<entity>/config.json`, written by the command | `.criterio/seleccion/<entity>/config.json`, written by the command | `.criterio/nomina/<entity>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-roles:roles-wake` | `/criterio-talent:talent-wake` | `/criterio-payroll:payroll-wake` |
| **What it does each day** | Decides whether new profiles or a report with open signals are due; if nothing is due, it stays quiet | Decides whether new CVs, a vacancy falling due or a report with open signals are due; if nothing is due, it stays quiet | Decides whether the payroll review is due, because of new documents or the weekly review, or a report with open signals; if nothing is due, it stays quiet |
| **What wakes it besides the clock** | A question somebody left in Rostrum | A question somebody left in Rostrum | A question somebody left in Rostrum |
<!-- /chro:configuracion -->

**Nobody edits a configuration file by hand.** It is said in the conversation and the command rewrites it.
The time to fill, data retention and what cannot be asked for come from the organisation's selection policy;
the standard is the one it chooses.

## The family's tests

**A single gate runs everything this repository checks**, for every family at once:

```
python3 scripts/verificar.py
```

What belongs to the CHRO is in [`tests/criterio-chro/`](../../tests/criterio-chro/): synthetic material with
a key the engine never sees, two control entities, where any signal is a failure, and the bias-test pairs.
**One signal too many counts the same as one too few**, and a pair that does not give the same result
blocks the version. What is planted and what the material does not test, in [`EVIDENCIA.md`](../../tests/criterio-chro/EVIDENCIA.md).

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.1.0 | Released | **Norma and Cándido, built, with the engine tested, the bias test and the first round with the agents**<br>· The commands, their skills and the engine, with the fifteen signals: Norma's profiles against their occupation, what cannot be asked for and the map; Cándido's CVs against their supporting documents, each candidate against the profile, candidate data and vacancies<br>· DANE's CUOC 2026 (F-03) and O*NET 31.0 (F-02), processed from their official download<br>· The sensitive data in the law of eight countries, each with its article (F-10 to F-17)<br>· The bias test: pairs of candidates identical except for one protected attribute must give exactly the same result<br>· Banking, retail and technology material, with two control entities<br>· Rounds 1 and 2 with both agents on the Colombian bank and its control, with the bias-test pairs: the seven defects they found, fixed | The engine against the key for all the material; with the agents, the Colombian bank and its control, with no false alarm in the control and every bias-test pair with not a single difference |
| 0.2.0 | Released | **The round with Norma and Cándido on the rest of the material**<br>· Round 3 with both agents on Mexican retail, Chilean technology and the Peruvian control, with its key and the bias-test pairs<br>· The selection policy states from which O*NET importance a skill is required (CHRO-8), and when grading, citing a section of the page counts as citing the page (CHRO-9) | Round 3 in Mexico, Chile and Peru, every bias-test pair without a single difference, and the Peru verification with no false alarm |
| 1.0.0 | Released | **Stable, and the launch**<br>· Round 4 with both agents on the Colombian bank and its control: CHRO-7 verified<br>· Extraction graded record by record: each profile, requirement, candidate and claim, as each field counts in the other families' records<br>· The launch: stable with rounds 3 and 4, it opens its 1.0.0 (decision 0021) | Rounds 3 and 4 in Colombia, Mexico, Chile and Peru: 73 of 73 signals, 1,738 data items and no control with a signal |
| 1.1.0 | Released | **Ecuador**<br>· An entity in retail in Ecuador, with every signal seeded, run by Norma and Cándido | Round 5 in Ecuador: 22 of 22 signals and 305 of 305 data items |
| 1.2.0 | Released | **Panama**<br>· A retail entity in Panama, with every signal seeded, run by Norma and Cándido | Round 6 in Panama: 22 of 22 signals and 305 of 305 data items |
| 1.3.0 | Released | **Manufacturing**<br>· A manufacturing entity in Peru, with every signal seeded, run by Norma and Cándido | Round 7 in Peru: 22 of 22 signals and 305 of 305 data items |
| 1.4.0 | Released | **DANE's CUOC and ATS exports**<br>· DANE's CUOC 2026, the official download, as the profile standard in Colombia<br>· Requisitions, applications and offers as the ATS exports them, with no personal data | Norma and Cándido: two profiles citing codes that do not exist in the CUOC (25291 and 24331), the knowledge and skills the CUOC requires and the profiles lack, and the 7 open requisitions within their target; José's test with synthesised real exports (2026-12-01) |
| 1.5.0 | Released | **More industries: oil and gas, healthcare and professional services**<br>· Test material for oil and gas in Ecuador, healthcare in Colombia and professional services in Colombia, with their documents, figures and situations<br>· The health and services profiles against CUOC, and the oil and gas one against O*NET | Cándido and Norma on the 3 entities: every expected signal in each (22, 29, 29), none extra; the material's two defects, corrected and verified (CHRO-10 and CHRO-11) |
| 1.6.0 | Released | **Brazil: the CBO, a vacancy's approvals and the one filled late**<br>· The CBO 2002 as occupational standard, from the export the organisation brings, with its six-digit code (F-06)<br>· The vacancy filled in the period after its time to fill and the one opened without the approvals the policy requires<br>· Gupy's tables and the policy's terms in Portuguese; the LGPD's list of sensitive data waits for its verified text (F-18)<br>· Test material for a Brazilian bank, in Portuguese | Norma and Cándido on the Brazilian bank: 26 of 26 signals, none extra, and 435 of 435 fields after correcting the key (CHRO-13); Brazil's phase-3 package, 4 of 4 against the analyst's key |
| 1.7.0 | Released | **Brazil: the quarter, the profile by its file and evidence that meets the requirement**<br>· The requirement's folders (10-perfis, 20-vagas, 30-candidatos) and the vacancy filled late within the months the organisation delivers<br>· A vacancy's profile recognised by its file<br>· A requirement's evidence must meet it (CHRO-14) | Brazil's phase-3 package, published as material: 10 of 10 signals against the analyst's key, none extra |
| 1.8.0 | Released | **The same assessment for everyone**<br>· Cándido checks that the assessment was the same for everyone: each vacancy's channels, the interview guide defined beforehand and every interview against it, the same test with the same threshold, credentials against their public registry check, references with consent, and every closed vacancy with its decision and response<br>· A guide or interview question on protected data is flagged with the article of the country's law, as in the profiles<br>· The selection-check command, with its skills sourcing-channels, structured-interview, assessment-record, credential-verification, reference-check and selection-decision | The engine against the key for all 12 entities: 271 signals raised, none missed, and the 12 bias-test pairs equal; the round with the agent is pending |
| 1.9.0 | Released | **Pay: bands, peer equity and offers**<br>· Norma compares each salary with its profile's band and with peers in the same profile, each person by code: a salary outside the band, a profile without a band and a gap larger than the policy allows with no justification<br>· Cándido compares each offer with its vacancy's profile band: outside the band without the exception approval, or with no band to compare against<br>· The salary-check and offer-check commands, with their salary-bands and offer-record skills; roles-setup asks for the gap the pay policy tolerates | The engine against the key of the 12 entities, with the pay policy in the documents; focused round with the agents |
| 2.0.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.1.0 | Released | **Payroll: Mercedes**<br>· Mercedes, the family's third agent (plugin criterio-payroll): the period's payroll against the law of Colombia, Ecuador and Peru, with 11 signals<br>· Salary against the minimum, every contribution against its rate and base, payments to leavers and repeated payments; the social security filing against the payroll; benefits against what has accrued and their deadline; overtime against its limit and premium<br>· It only calculates with rules verified at their official source; the rest are reported as not processed, with their rule. The Tax Code art. 114-1 exemption is confirmed by the person in the setup<br>· What the payroll does not carry or has no mapping for is not compared, and the report says so | Round 15: banking in Colombia, retail in Ecuador, manufacturing in Peru and a control, with its key: 19 of 19 signals and none extra |
| 2.2.0 | In progress | **Efficiency in every command**<br>· The clock writes and records every due report in a single engine call, and processes only what is new in the scan<br>· Scans and setups ask for the report in a single engine call (reporte --revisar) instead of computing and then reporting<br>· No test runs on a family that is not optimized (decision 0041), and every test opens a country or an industry (decision 0040) | The engine, against the family's material (evaluar.py); the new cost is measured in the next published round, against the baseline |
| Increment 16 | Next | **ESCO**<br>· ESCO as a third standard, once its Spanish and Portuguese download and its reuse terms are verified | An entity with ESCO, with its key |

<!-- /hoja de ruta -->

## The family's skills

<!-- chro:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Nineteen distinct skills across the three agents. **The ones they share are literal copies, not an imported module**: an installed plugin has to run on its own. `scripts/sincronizar.py` copies them and `scripts/sincronizar.py --check` fails if they drift.

| Skill | Norma | Cándido | Mercedes |
|---|:--:|:--:|:--:|
| `assessment-record` | · | ● | · |
| `benefits-provisions` | · | · | ● |
| `credential-verification` | · | ● | · |
| `cv-record` | · | ● | · |
| `employee-master` | · | · | ● |
| `occupation-standard` | ● | · | · |
| `offer-record` | · | ● | · |
| `payroll-concepts` | · | · | ● |
| `payroll-intake` | · | · | ● |
| `profile-record` | ● | · | · |
| `reference-check` | · | ● | · |
| `salary-bands` | ● | · | · |
| `selection-decision` | · | ● | · |
| `selection-policy` | · | ● | · |
| `social-security-filing` | · | · | ● |
| `sourcing-channels` | · | ● | · |
| `structured-interview` | · | ● | · |
| `talent-intake` | ● | ● | · |
| `working-time` | · | · | ● |
<!-- /chro:skills-familia -->

## Status

<!-- chro:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Norma** · Job profiles | `criterio-roles` · 10 commands, 4 skills | The engine, tested; with the agent, every entitie in the material, up to round 11 · [results](../../tests/criterio-roles/RESULTADOS.md) |
| **Cándido** · Selection | `criterio-talent` · 12 commands, 10 skills | The engine, tested; with the agent, every entitie in the material, up to round 11 · [results](../../tests/criterio-talent/RESULTADOS.md) |
| **Mercedes** · Payroll | `criterio-payroll` · 9 commands, 6 skills | The engine, tested; with the agent, every entitie in the material, up to round 11 · [results](../../tests/criterio-payroll/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /chro:estado -->
