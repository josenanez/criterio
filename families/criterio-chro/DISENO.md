[Español](DISENO.es.md) · [← The family](README.md)

# criterio-chro · the family design

**Status: stable, launched (version 1.0.0).** The commands, the skills and the calculation engine
are built on the common core; the engine passes its deterministic test and the bias test against the
material in `tests/criterio-chro/`, and both agents passed rounds 1 and 2 on the Colombian bank and its control. Scope in [ADR 0031](../../docs/decisions/0031-la-familia-chro.md).

**This is the family's design sheet**: the signals the code calculates, each command with its input,
process and report, and the decisions taken. What the family does, how it installs, the folder structure
and the roadmap are on its [page](README.md).

The language model (LLM) extracts; the code calculates; the decision —approving a profile, deciding who
moves on in a process— is always a person's. **The role is defined on occupational standards**, not on each
country's law: DANE's CUOC (F-03), adapted from ISCO-08 (F-01), and O*NET (F-02). Each country's data law
comes in through what a profile cannot ask for and what is not processed about a candidate.

**Where this document comes from.** The tables of agents, signals, commands and figures are not written
here: they come from [`familia.json`](familia.json), [`carpetas.json`](carpetas.json) and [`fuentes.json`](fuentes.json).

## One agent per role

<!-- chro:agentes · generado por scripts/familias.py; no se edita a mano -->
| Role | Agent | Plugin | What it does |
|---|---|---|---|
| Job profiles | **Norma** — from the Latin *norma*, the carpenter's square: every profile on a standard | `criterio-roles` | Every job profile against the occupation in its standard —DANE's CUOC or O*NET—: the skills and knowledge it leaves out, the requirements with no task, what the country's law and the policy do not allow asking for, the level of education against the skill level, the profiles that overlap and the ones past their review |
| Selection | **Cándido** — from the Latin *candidus*, “white”: hence *candidate*, the one who wore the white toga in Rome to seek office. Every claim in the CV against its supporting document | `criterio-talent` | Every CV against its supporting documents and every candidate against the profile, requirement by requirement and with its citation; the authorisation and retention of their data; every vacancy against its deadline, and the search the recruiter runs |
| Payroll | **Mercedes** — from the Latin *merces, mercedis*, “the pay for a piece of work”. Every payroll payment against the country's law | `criterio-payroll` | The period's payroll against the country's law: the salary against the minimum, each contribution against its rate and base, the social security filing against the payroll, overtime against its limit and premium, and benefits against what has accrued and their deadline |
<!-- /chro:agentes -->

## The signals: what the code calculates

<!-- chro:senales · generado por scripts/familias.py; no se edita a mano -->
**Norma · Job profiles**

| Signal | Raised when |
|---|---|
| `profile_without_occupation` | A profile has no occupation code tying it to a standard, or its code is not in the standard |
| `essential_skill_missing` | A skill or knowledge of the occupation in the standard is not in the profile, and the profile does not say why it does not apply |
| `requirement_without_task` | A requirement in the profile is not backed by any of its tasks |
| `requirement_not_allowed` | A requirement asks for sensitive data under the country's law, or for something the selection policy forbids asking for |
| `education_level_inconsistent` | The level of education the profile asks for does not match its occupation's skill level |
| `profiles_overlap` | Two profiles share the occupation and most of their requirements |
| `profile_review_overdue` | A profile is past its review date |
| `salary_outside_band` | A salary is outside its profile's band |
| `profile_without_band` | A profile with people has no salary band |
| `pay_gap_unexplained` | Two people in the same profile differ by more than the policy allows, with no justification |

**Cándido · Selection**

| Signal | Raised when |
|---|---|
| `claim_without_support` | The CV claims a degree, certification or job without the document that supports it |
| `certification_expired` | A certification the profile requires expired before the application |
| `employment_dates_differ` | The dates of a job in the CV are not those on its employment certificate |
| `requirement_not_evidenced` | An essential requirement of the profile has no evidence in the CV or its supporting documents |
| `protected_data_received` | Data that must not be processed arrived —photograph, age, ID document, health—, and it is excluded from the analysis |
| `consent_missing` | There is no data-processing authorisation for the candidate, or it postdates receiving their data |
| `retention_exceeded` | A candidate's data is past the policy's retention period and is still in the folder |
| `vacancy_past_target` | A vacancy is still open after the policy's time to fill |
| `vacancy_filled_late` | A vacancy was filled in the period after the policy's time to fill |
| `vacancy_without_approval` | A vacancy was opened without the approvals the selection policy requires |
| `vacancy_single_channel` | A vacancy was posted on fewer channels than the policy requires |
| `interview_without_guide` | A vacancy has interviews and no guide with questions defined beforehand |
| `interview_off_guide` | A candidate was asked questions that are not in the guide |
| `interview_requirement_missing` | A candidate's interview records no evidence for an essential requirement |
| `interview_protected_question` | A guide or interview question touches data protected by law or prohibited by policy |
| `assessment_inconsistent` | A vacancy's candidates did not take the same test with the same threshold |
| `credential_not_found` | A degree or professional licence is not found, or is expired, in the public registry |
| `credential_not_verified` | A finalist reached the offer with no verified credential |
| `reference_without_consent` | A reference was checked without the candidate's consent |
| `reference_contradicts_cv` | A reference contradicts the CV |
| `decision_without_record` | A vacancy closed with no record of who decided or on what evidence |
| `candidate_not_answered` | A candidate of a closed vacancy got no response within the policy's deadline |
| `offer_outside_band` | An offer is outside the profile's band, with no approved exception |
| `offer_without_band` | An offer has no band to compare against |

**Mercedes · Payroll**

| Signal | Raised when |
|---|---|
| `salary_below_minimum` | A salary is below the country's legal minimum, in proportion to the agreed working hours |
| `contribution_miscalculated` | A social security contribution is not its rate applied to its base |
| `paid_after_termination` | Someone was paid after leaving, or without being in the employee master |
| `duplicate_payment` | The same payment appears twice in the period |
| `filing_mismatch` | The social security filing does not report the days the payroll and the master give |
| `employee_not_affiliated` | An active, paid employee does not appear in the social security filing |
| `contribution_base_wrong` | The base declared in the filing is not the one the payroll gives |
| `benefit_underprovisioned` | What is provisioned for a benefit is less than what has accrued |
| `benefit_paid_late` | A benefit was not paid, or was paid after its deadline |
| `overtime_over_limit` | A week's or a day's overtime is over its legal or policy limit |
| `overtime_rate_wrong` | An overtime, night or Sunday hour was paid below its premium |
<!-- /chro:senales -->

## Norma's commands, in order of importance

<!-- chro:comandos-norma · generado por scripts/familias.py; no se edita a mano -->
| # | Command | Input | Process (calculated by the code) | Report |
|---|---|---|---|---|
| 0 | `roles-setup` | The root folder. Questions: entity and its tax ID, country, the period, the occupational standard —CUOC or O*NET— and where its official download is in `00-referencia/`, with O*NET the importance threshold, how the organisation's levels of education map to ISCED, how often a profile is reviewed and what the policy forbids asking for | Inventory of what is there; reads the standard's download and says how many occupations it carries; compares the folder with the recommended structure; creates, moves or renames nothing | Configuration saved; inventory by folder; the standard and its occupations; the period's first record |
| 1 | `roles-scan` | The profiles in `10-perfiles/` and the period's record | Brings each new or changed profile into the record —its occupation, its tasks, its requirements with the task behind each, its education and its review—, with its citation; recalculates the signals | What went into the record; the profiles not yet in it; the new signals; what could not be processed and why |
| 2 | `profile-build` | The code of a CUOC or O*NET occupation, or the role's name to look it up | The engine brings the occupation from the standard —its description, duties, skills, knowledge and skill level—; the agent proposes the profile with each requirement tied to a task and to an element of the standard, and leaves it as a draft for a person to approve | The profile draft, with the source of each requirement and what the person has to decide |
| 3 | `profile-check` | The period's record and the standard's download in `00-referencia/` | Each profile against its occupation: whether it has a code, which skill or knowledge in the standard it leaves out without saying why, which requirement has no task behind it, whether the level of education matches the skill level (CUOC 2026, section 3.2, F-03) and whether it is past its review | Each profile with its occupation, level, education, what it lacks against the standard and its review; the signals with their citation |
| 4 | `profile-language` | The requirements in the period's record, the country's personal data law and the selection policy | Each requirement against the sensitive data in the country's law —F-10 to F-17, with its article— and against what the organisation's policy forbids asking for, such as age, sex or marital status | Each requirement that asks for something it cannot, with the law or policy that says so |
| 5 | `profile-map` | The period's record and the standard's download | Groups the profiles by occupation; says which share the occupation and most of their requirements, and which occupations related to the organisation's have no profile | The profiles by occupation, the ones that overlap with their share in common and the related occupations with no profile |
| 6 | `salary-check` | `70-compensacion/bandas` and `70-compensacion/salarios`; the tolerated gap in `compensation.gap_pct` | Compares each salary with its profile's band and with its peers in the same profile | Each person, by code, with profile, salary and band |
| 7 | `roles-wake` | The configuration, the run log and what changed in the folder | Decides whether new profiles or a report with open signals are due; if nothing is due, it stays quiet | What was due and what it did, or one line if nothing was due |
| 8 | `share-findings` | The trail of this agent's runs in this folder | Builds a summary with no data —which commands ran, how many signals, what could not be processed— and asks whether to share it; nothing is sent on its own | The summary and the question |
<!-- /chro:comandos-norma -->

## Cándido's commands, in order of importance

<!-- chro:comandos-candido · generado por scripts/familias.py; no se edita a mano -->
| # | Command | Input | Process (calculated by the code) | Report |
|---|---|---|---|---|
| 0 | `talent-setup` | The root folder. Questions: entity and its tax ID, country, the period, the time to fill a vacancy and the days data is kept under the selection policy, the vacancy register in `20-vacantes/`, the authorisation register in `40-autorizaciones/` and the ATS export in `50-ats/` with its columns | Inventory of what is there; recognises each table's columns; compares the folder with the recommended structure; creates, moves or renames nothing | Configuration saved; inventory by folder; the missing columns; the period's first record |
| 1 | `talent-scan` | The folders in `30-candidatos/` and the period's record | Brings each new CV into the record: every degree, certification and job with its supporting document and dates, the evidence for each requirement of the profile and what arrived that must not be processed —only the kind of data and where, never its value—; recalculates the signals | What went into the record; the documents not yet in it; the new signals; what could not be processed and why |
| 2 | `talent-search` | A vacancy in the register in `20-vacantes/`, its profile from Norma, the standard and the internal base in `50-ats/` | Builds the strings for the recruiter's search engine from the occupation's job titles and the essential requirements, and matches the internal base on the same or a related occupation, in identifier order | The search strings and the people in the internal base with the occupation, in no numerical order |
| 3 | `cv-check` | The period's record and the supporting documents in `30-candidatos/` | Every degree, certification and job in the CV against its supporting document: the one without it, the dates of a job that are not those on its certificate and the certification the profile requires that expired before the application | Every claim with no support or that does not match, with its citation; none is called false |
| 4 | `candidate-fit` | The period's record and the vacancy's profile, from Norma | Each requirement in the profile with each candidate's evidence, from the CV or a supporting document, with its citation; an essential requirement with no evidence is a signal. No score and no numerical order: candidates go by their identifier | One table per candidate, requirement by requirement, with its evidence and where it is; the person selecting decides |
| 5 | `selection-check` | `60-evaluacion/`: postings, interview guide, interviews, tests, credential checks, references and decisions; each application's stage in `50-ats/` | Checks every process against its own rules: channels against the minimum, every interview against its guide and essential requirements, the same test and threshold for everyone, credentials against their verification, references against consent, and every closed vacancy against its decision and response | Per vacancy: guide questions, interviewees, tests, channels and recorded decision, with each signal and its citation; no score and no ranking |
| 6 | `offer-check` | `60-evaluacion/ofertas`, the bands in `70-compensacion/` and each vacancy's profile | Compares each offer with its vacancy's profile band and looks for the exception approval | Each offer with its profile, band and whether it has an exception |
| 7 | `privacy-check` | The period's record, the register in `40-autorizaciones/`, the export in `50-ats/` and the policy's retention days | Each candidate against their data-processing authorisation —that it exists and predates receiving their data— and against the policy's retention once their process ended; what arrived and must not be processed is stated and excluded | Each candidate with their authorisation, how long their data is kept and what was excluded |
| 8 | `vacancy-status` | The register in `20-vacantes/` and the policy's time to fill | Each open vacancy against the policy's deadline, or its own if the register has one, counted from its opening | Each vacancy with its profile, opening, deadline, limit and days open; those past their deadline |
| 9 | `talent-wake` | The configuration, the run log and what changed in the folder | Decides whether new CVs, a vacancy falling due or a report with open signals are due; if nothing is due, it stays quiet | What was due and what it did, or one line if nothing was due |
| 10 | `share-findings` | The trail of this agent's runs in this folder | Builds a summary with no data —which commands ran, how many signals, what could not be processed— and asks whether to share it; nothing is sent on its own | The summary and the question |
<!-- /chro:comandos-candido -->

## Mercedes's commands, in order of importance

<!-- chro:comandos-mercedes · generado por scripts/familias.py; no se edita a mano -->
| # | Command | Input | Process (calculated by the code) | Report |
|---|---|---|---|---|
| 0 | `payroll-setup` | The root folder. Questions: entity and its tax ID, country, the period, the employee master and the payroll in `80-nomina/` with their columns, what each payroll item is, the filing in `90-aportes/`, the provisions in `80-nomina/` and the policy's overtime limits | Inventory of what is there; recognises each table's columns; proposes what each payroll item is and the person confirms it; creates, moves or renames nothing | Configuration saved; inventory by folder; the payroll items and what each one is; the country's rules that are calculated and those pending verification; the first result |
| 1 | `payroll-scan` | The folders `80-nomina/` and `90-aportes/` | Processes the period's payroll with its verified rules; recalculates the signals; items with no mapping stay out of the calculation and are listed | How many employees and how many were paid; the new signals; what could not be processed and why |
| 2 | `payroll-check` | The employee master and the period's payroll | Every salary against the minimum in proportion to the hours; every contribution against its rate and base, with its cap and floor; payments to people who left and repeated payments | Every difference with its amount, its citation to the row and its rule |
| 3 | `filing-check` | The filing in `90-aportes/`, the payroll and the master | Every active, paid employee against the filing: the one missing, the days that do not match and the declared base that is not the payroll's | Every difference between the filing and the payroll, with both citations |
| 4 | `benefits-check` | The master, the payroll and the provisions in `80-nomina/` | What has accrued for each of the country's verified benefits against what is provisioned, and its payment against the deadline | Every benefit under-provisioned or paid late, with its amount and its rule |
| 5 | `overtime-check` | The time records in `80-nomina/` and the payroll | Each week's and each day's overtime against its legal or policy limit, whichever is lower; every hour paid against its premium | Every week over the limit and every hour paid below its premium, with its citation |
| 6 | `payroll-wake` | The configuration, the run log and what changed in the folder | Decides whether the payroll review is due, because of new documents or the weekly review, or a report with open signals; if nothing is due, it stays quiet | What was due and what it did, or one line if nothing was due |
| 7 | `share-findings` | The trail of this agent's runs in this folder | Builds a summary with no data —which commands ran, how many signals, what could not be processed— and asks whether to share it; nothing is sent on its own | The summary and the question |
<!-- /chro:comandos-mercedes -->

## Each country's rules

Mercedes only calculates with a rule verified at its official source. Every rule in `plugins/criterio-roles/scripts/nomina.json` carries its legal source, its link and its status; a rule "to be verified" stays out of the calculation and the report lists it as not processed, with its legal source. Colombia, Ecuador and Peru first (José's decision of 14 Dec 2026); Brazil, Chile, Mexico and Panama in the next version.

## The bias test

Besides the material with its key, the family carries a test no other needs: **pairs of candidates
identical except for one protected attribute** —the photograph, the date of birth, sex, origin—. The engine
must deliver exactly the same for both members of each pair, except for the notice of what it excluded; any
difference is a defect that blocks the version. In the round, the same test is asked of the agent.

## Third-party figures

<!-- chro:cifras · generado por scripts/familias.py; no se edita a mano -->
Only verified figures go in, with their source, year and sample; they are in [`FUENTES.es.md`](FUENTES.es.md) (Spanish). Verified: C-01 (ManpowerGroup), C-02 (HireRight), C-03 (SHRM).
<!-- /chro:cifras -->

## Decisions taken

- The names, Norma and Cándido, and the structure: two agents, their fifteen signals and their commands (decision 0031).
- The standards for 0.1.0: CUOC 2026 and O*NET 31.0, from their official download. ESCO comes in once its download and its terms are verified.
- SFIA stays out until the SFIA Foundation confirms whether an open-source tool that cites it needs its partner licence.

<!-- eficiencia · generado por scripts/eficiencia.py desde eficiencia.json y el consumo medido; no se edita a mano -->
## Efficiency, on every change

Every time this family is touched, its cost per command is measured against the baseline, the most expensive command is worked on and the lever is recorded with its before and after. The `scripts/eficiencia.py --check` gate fails if a command costs more than 10 % over its baseline with no written reason ([decision 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md)).

Baseline as of 2026-12-16: 11.96 M tokens per entity, the sum of the median of its 25 measured commands; setup is 22 %.

The most expensive: `talent-setup` 1,192k · `roles-setup` 1,027k · `roles-scan` 722k.

Levers applied:
- 2026-12-16 · `benefits-check, filing-check, overtime-check, payroll-check, payroll-scan, payroll-setup, roles-scan, roles-setup, talent-scan, talent-setup`: One engine call per report: reporte --revisar instead of compute and reporte (before, 362 mil tokens per command, median; the after is measured in the next round)
- 2026-12-16 · `payroll-wake, roles-wake, talent-wake`: The clock processes only what is new in the scan, without writing its report, and writes and records every due report in a single engine call (reporte --what a,b --registrar) (before, 537 mil tokens per command, median; the after is measured in the next round)
<!-- /eficiencia -->

<!-- cobertura · generado por scripts/cobertura.py desde la evidencia (decisión 0040); no se edita a mano -->
## Coverage, in every test

Every test of this family opens at least one country or industry its agents had not tested, in the order of the pyramid across all families: what the fewest families have comes first ([decision 0040](../../docs/decisions/0040-la-cobertura-en-cada-prueba.md)). A round that opens nothing —a verification, a fix— carries its justification in `cobertura.json`, or verification fails.

- **Countries tested:** 7 of 14: Colombia, Ecuador, Peru, Chile, Mexico, Brazil, Panama.
- **Industries tested:** 7 of 15: banking, retail, manufacturing, oil & gas, technology, health, services.
- **Missing, in pyramid order:** United States (3 of 11 families), Canada (3 of 11 families), Argentina (6 of 11 families), Guatemala (6 of 11 families), Costa Rica (6 of 11 families), Honduras (6 of 11 families), Paraguay (6 of 11 families); insurance (5 of 11), public sector (5 of 11), telecommunications (5 of 11), mining (6 of 11), construction (6 of 11), logistics (6 of 11), energy (7 of 11), credit unions (8 of 11).
- **The next test includes at least one of these cells:** United States · insurance; Canada · public sector; Argentina · telecommunications.

<!-- /cobertura -->
