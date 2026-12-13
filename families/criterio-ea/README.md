<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-ea-oscuro.svg"><img src="../../docs/img/marca/en/criterio-ea-claro.svg" alt="Criterio EA · Executive office" height="48"></picture>

# criterio-ea · the executive office family

**One agent and a portal, around her records.** Ofelia extends whoever assists the executive —the
president, the general manager—: she arrives with the week against the meetings and commitments,
the pack for each governing body's next meeting, the draft minutes and the correspondence that needs
a reply. **She prepares; she does not recommend or decide, and she never sends anything.**

[Español](README.es.md) · [← Criterio](../../README.md) · Apache 2.0

![Ofelia and Rostrum](../../docs/img/en/robots-ea.gif)

| | |
|---|---|
| **Scope** | One executive's office: the calendar, the meetings of the governing bodies it follows —board, executive committee, board committees—, their minutes, the commitments and the correspondence |
| **Goal** | That the executive arrives at every meeting prepared and no agreement is left without an owner or a date |
| **Made up of** | [Ofelia](../../plugins/criterio-assistant/README.md) · [Rostrum](../../plugins/criterio-server/README.md), only if the office decides to publish |
| **The support** | The work framework that defines the role and what it costs today, with its source, year and sample: [`FUENTES.es.md`](FUENTES.es.md) |
| **Status** | Built and tested on synthetic material from two countries —Colombia and Ecuador—: the engine, against the material's four offices; the agent, in [the rounds with the agent](../../tests/evidencias/familias/ea/RONDAS.md). **Not yet tested on a specific executive's office** |
| **Approach** | Prepare, without recommending: each decision arrives with its options in the order the documents bring them |
| **Commitment** | Creating, sharing and preserving knowledge is a professional obligation |
| **What it is not** | It does not replace whoever assists the executive or the board secretary: it does not send, schedule, accept or move anything, does not prioritise for the executive and does not evaluate a person or a team |
| **Licence** | [Apache 2.0](../../LICENSE) |
| **What comes next** | Travel and each calendar and email provider's exports: [the roadmap](#roadmap) |

---

## What the family does

The executive office has one role that cuts across everything —the calendar, the meetings, the
minutes, the commitments and the correspondence—, so the family has a single agent. She carries a
person's name because **she is the extended capability of a person**, and her name points at what
she does: **Ofelia** —from the Greek *ōphéleia*, «help»— is the one who prepares.

Ofelia sets the executive's week beside the meetings and commitments: which meetings clash, which
meeting has no materials by the configured number of days, which minutes are still unsigned, which
agreement has no owner or date, which commitment fell due without a document to back it and which
email is waiting for a reply. What nobody does today and she does: **check every agreement in every
set of minutes against its owner and its date, and count how many times each commitment moved.**

For each item that calls for a decision she builds its record —the options the documents bring, the
evidence for each one with its citation, what is still unknown and the dates that set the deadline—
and **does not rank them.** Board secretariat is a mode of Ofelia, not a separate agent
([ADR 0012](../../docs/decisions/0012-scope-asistente-ejecutivo.md)).

**She can be installed today**, with her own plugin, and carries the same debt as the other
families, written on her page: **the engine and the agent's extraction are tested on synthetic
material; nothing has yet been tested on an executive's office.**

---

## How she operates

The language model (LLM) extracts; the code calculates; the decision —what is accepted, what is
sent, what comes first— is always made by a person. **The engine processes directly** the calendar
exported as .ics —recurrences, exceptions, moved occurrences and time zones, with its self-test—, the
headers of each saved email and what is in each meeting's folder. The agent brings to the record what
only a written document holds: the agreements and commitments in the minutes or notes, the decisions
with their options and what each email asks for, each with its citation.

**Exports, not accounts.** Ofelia does not connect to the mailbox or the calendar: she processes what
the office exports. A direct connection is a separate decision, with its own privacy review.

**Automated**: she processes the documents, calculates the signals and prepares each deliverable
without intervention. **Semi-automated** when a fact is missing that no document holds —who sits on
a governing body, the thresholds—: then she asks the person, says what she asked and carries on with
the answer.

## The agent and her records

| Record | One per | What it holds | Who writes it |
|---|---|---|---|
| Meeting record | Meeting of a governing body | The agenda, the agreements with their owner and date, the commitments and each decision with its options and evidence | Ofelia; the governing body signs the minutes |
| Correspondence record | Saved email | Who wrote, what they ask, by when and whether a reply is saved | Ofelia; a person sends the reply |

Every item cites the document it comes from and its date. «Not found» is a valid answer.

### The seven invariants

1. **She prepares; she does not recommend or decide.** A decision's options go in the order the
   documents bring them, with none marked as better.
2. **She never sends, schedules, accepts or moves anything.** She writes drafts only in
   `90-borradores/`, with «BORRADOR» in the name and in the text, and never files one in `40-acta/`.
3. **She writes only in what is hers**: `estado-direccion/`, `.criterio/direccion/` and
   `90-borradores/`. She does not edit original minutes, calendars or emails.
4. **A commitment is not declared done without a document to back it.** Each belongs to the minutes
   where it was born; project commitments are Samuel's and are cited from his record, not recomputed.
5. **The model extracts, the code calculates.** Every date, clash, deadline or count in a report
   comes from `asistente.py`; if the engine does not give it, it is not written.
6. **She does not process what is excluded**, and every report says which folders she excluded.
7. **Her report is not published in Rostrum by default.** The executive's office is among the most
   sensitive things an organisation has; publishing is a configuration decision.

The first is the easiest to break for convenience: an assistant who ranks the options has already
decided which one the executive sees first. It is not a documentation recommendation: it is a
constraint on what the record holds, and the engine rejects a record that carries a ranking or a
recommended option.

## What stays with people

The role remains whole. This extends capacity; it does not replace a function. And the argument is
not one of courtesy, it is structural:

> **The agent's input is produced by her person's non-delegable work.**

Ofelia needs someone to export the calendar and save the emails that matter, because she connects
to no account; the governing body to sign its minutes, because without minutes there are no
agreements to check; and someone to record when a commitment was met, because without evidence
there is no completion.

Removing the person does not leave the agent on her own: it leaves her without input. **And Ofelia
does not send, negotiate a date, represent the executive or decide what goes on the agenda.**

## The recommended folder structure

Recommended, not mandatory ([ADR 0007](../../docs/decisions/0007-estructura-recomendada.md)): the
agent processes the folder as it is. `ea-setup` compares what it finds with this structure and, on
every run, says which file is out of place and where it would go; it does not create, move or rename
anything in the office's documents. Numbering goes in tens, as in the other families.

<!-- ea:carpetas · generado por scripts/familias.py; no se edita a mano -->
One folder per executive being assisted. Inside it, the office's reference files, the calendar, the correspondence, the drafts Ofelia prepares and one folder per meeting of each governing body.

```
direccion/
└── <ejecutivo>/
    ├── 00-referencia/
    ├── 10-agenda/
    ├── 20-correspondencia/
    ├── 30-viajes/
    ├── 90-borradores/
    └── organos/<órgano>/<AAAA-MM-DD>/
        ├── 10-convocatoria/
        ├── 20-material/
        ├── 30-notas/
        └── 40-acta/
estado-direccion/
```

**`<ejecutivo>/`** · One executive's office

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The governing bodies being followed —board, executive committee, board committees—, their members and their meeting calendar | Ofelia |
| `10-agenda/` | The calendar exports in .ics, with the export date in the name | Ofelia |
| `20-correspondencia/` | The emails saved as files, one per message: .eml, or Outlook's .msg | Ofelia |
| `30-viajes/` | The itinerary of each trip —the agency's, the airline ticket—, one per trip, with the departure date in the name, and each trip's expenses with their receipts | Ofelia |
| `90-borradores/` | The only place among the documents where Ofelia writes: draft minutes and draft replies, with «BORRADOR» in the name | Ofelia |

**`organos/<órgano>/<AAAA-MM-DD>/`** · One meeting of a governing body, with its date as the folder name

| Folder | What goes in | Agent |
|---|---|---|
| `10-convocatoria/` | The notice of meeting and the agenda | Ofelia |
| `20-material/` | The materials sent to members before the meeting | Ofelia |
| `30-notas/` | The notes or transcript of the meeting | Ofelia |
| `40-acta/` | The signed minutes. Ofelia never files a draft here | Ofelia |

**`estado-direccion/`** · What Ofelia writes: the configuration, the record of each meeting, thread and export, and the reports. No person edits it, and Ofelia writes nowhere else except `90-borradores/`.
<!-- /ea:carpetas -->

A file without the expected format is not guessed: it is reported with what it lacks.

## Installing the family

It needs Claude Code 2.1.110 or later; if something fails, [the installation step by step](../../docs/instalacion.md).

**The family installs at once.** The `criterio-ea` plugin brings the agent and Rostrum, and
`/criterio-assistant:ea-setup` configures her.

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-ea@criterio
/criterio-assistant:ea-setup
```

After that, you ask the agent in your own words, without knowing what each command is called: `/criterio-assistant:ofelia`
([decision 0027](../../docs/decisions/0027-cada-agente-se-pide-en-palabras.md)).

**In Claude Cowork** — Customize → Browse plugins → Personal → **+** → Add marketplace from GitHub
→ `josenanez/criterio`.

After installing, `/criterio-assistant:ea-setup` looks at the folder, asks the questions no document
answers and produces a first result on the office's documents. **Nobody edits a configuration file
by hand.**

## What the agent answers for, and where her detail is

<!-- ea:familia-agentes · generado por scripts/familias.py; no se edita a mano -->
| | What it answers for | What it never does | Its page | Its tests |
|---|---|---|---|---|
| **Ofelia** · executive assistant | The executive's day to day: the calendar against their commitments, the preparation of each governing-body meeting with the record of each decision, the draft minutes, the follow-up of commitments and the correspondence that needs a reply | It does not send, schedule, accept or move anything; it does not recommend an option, prioritise for the executive, declare a commitment done without evidence or evaluate a person or a team | [criterio-assistant](../../plugins/criterio-assistant/README.md) · 12 commands, 8 skills | [results](../../tests/criterio-assistant/RESULTADOS.md) |
| **Rostrum** · the portal | Publishing what the agents write where the team will see it, and taking the question from whoever will not open a folder | **Never writes the state or recalculates anything**, and decides nothing | [criterio-server](../../plugins/criterio-server/README.md) · 3 commands, one for every family | [results](../../tests/criterio-server/RESULTADOS.md) |
<!-- /ea:familia-agentes -->

The commands, one by one —what they do, what they take, what they process and what they write—, are
in the [command manual](../../docs/manual.md); their input, process and report, with the signals the
engine calculates, in the [family design](DISENO.md); and the answers to what people ask most, in the
[frequently asked questions](PREGUNTAS.md).

## In Rostrum, only if the office decides

**Ofelia's report is not published in Rostrum by default.** If the configuration says so,
`/criterio-server:server-setup` finds her configuration in `.criterio/direccion/<ejecutivo>/` and adds
it to the map, with the office folder marked with `_CRITERIO_DIRECCION.txt`. Rostrum recalculates
nothing, does not write to the state and authenticates no one: it is published behind the access
control the organisation already has.

→ [Rostrum: its README, with the routes and what to ask your organisation for](../../plugins/criterio-server/README.md)

## How she is configured and how often she runs

<!-- ea:configuracion · generado por scripts/familias.py; no se edita a mano -->
| | Ofelia |
|---|---|
| **Installs as** | `criterio-assistant` |
| **Instances** | One per executive |
| **Configured with** | `/criterio-assistant:ea-setup` |
| **How long that takes** | Fifteen minutes |
| **What you have to tell it** | The executive and who assists them, the governing bodies in `00-referencia`, the excluded folders, the thresholds —days before a meeting for the materials, days for the minutes, date changes that count, maximum age of the calendar—, whether it publishes to Rostrum and the terms |
| **Where it lands** | `.criterio/direccion/<executive>/config.json`, written by the command |
| **The one you put on a clock** | `/criterio-assistant:ea-wake` |
| **What it does each day** | Decides what is due: the meetings entering the window, pending minutes, correspondence deadlines and a weekly review |
| **What wakes it besides the clock** | A question somebody left in Rostrum |
<!-- /ea:configuracion -->

**Nobody edits a configuration file by hand.** It is said in the conversation and the command
rewrites it. The plugin ships its `scripts/config.example.json` to see the full shape without
installing anything; the days, the counts and the calendar's maximum age are each office's
configuration, with a declared default.

### She stays quiet when there is nothing

The clock command produces nothing when nothing is due, and then the output is one line: what was
checked and when it comes back. One summary a week. An assistant that produces a report to say there
is no news teaches people to ignore her.

### What is **not** scheduled

**She is not scheduled without a yes.** She brings the command a clock invokes, and the clock lives
outside the plugin —a Claude Cowork scheduled task, or the operating system's scheduler invoking
Claude non-interactively—, and Ofelia's setup offers to set it up and creates it only with a yes (decision 0028). If the office does not want unattended runs, the commands work run by
hand.

## The family's tests

**One gate runs everything this repository checks**, for every family at once:

```
python3 scripts/verificar.py
```

What belongs to the EA is in [`tests/criterio-ea/`](../../tests/criterio-ea/): a president's office
and a general manager's office with seeded defects, and one control office per country with no
defect —and with the cases that look like one—, where any signal is a failure. Every signal is
seeded at least once. `evaluar.py` runs the engine and compares each signal by name and key: **one
too many counts the same as one too few.**

| What is checked | Why |
|---|---|
| That every seeded signal is raised, and none in the controls | It is what separates a signal from noise |
| That a meeting in another time zone clashes only after the clock change, and that a free or cancelled event does not | The real calendar has recurrences, exceptions and time zones |
| That an old calendar warns and gives no clashes | A clash computed on an old calendar is false |
| That a draft in `40-acta/` is reported and the excluded folder is not processed | They are the rules of real operation |
| That the report is not published in Rostrum by default | The executive's office is sensitive |

**The agent's result, generated from the run**, on
[its page](../../tests/criterio-assistant/RESULTADOS.md). What is seeded in each office and the
signal it must raise, **and what the material does not test**, in
[`EVIDENCIA.md`](../../tests/criterio-ea/EVIDENCIA.md). Every output of the agent, its cost and its
grade, in [the family's rounds](../../tests/evidencias/familias/ea/RONDAS.md).

## Roadmap

<!-- hoja de ruta: generado por scripts/hoja.py desde hoja-de-ruta.json; no se edita a mano -->

The family grows in increments. Each one is a version with its full test and its statistical analysis published, with the same metrics, so the evolution can be compared.

| Version | Status | What goes in | Test |
|---|---|---|---|
| 0.12.0 | Released | **Ofelia, built and tested with the full round with the agent**<br>· Ofelia's commands, her skills and the engine: the .ics calendar with recurrences and the clock change, saved email, the governing bodies' meetings and commitments with Samuel's rules<br>· She prepares each decision with its options and evidence, without ranking or recommending<br>· Colombia and Ecuador, in a president's office and a general manager's office, and two control offices | Round 1: Ofelia on the four offices, 14 of 14 signals and 76 of 78 data points, with one extra signal in a control; every defect it found, with its fix and its verification |
| 1.0.0 | Released | **Travel, and each provider's exports**<br>· Itineraries against the calendar<br>· The .ics that Outlook and Google Calendar export and Outlook's .msg email, each with its material: what really changes from one office to another, not the country<br>· The material seeds at least 73 signals, what a 95% floor with no misses needs (decision 0020), and the round with the agent runs again on all of it | Round 2 with the agent on the four offices, each with its provider —Outlook or Google—: 85 of 85 signals and 144 of 146 data points on the first run, no signal in the controls; the defect it found, in the material, with its fix and its verification |
| 1.1.0 | Released | **The family at once, and each agent in words**<br>· The family installs with a single plugin, criterio-ea, which brings its agents and Rostrum (decision 0026)<br>· Its setup does not ask again what was already answered in the conversation<br>· Each agent is asked in words, by name, and runs the command that does it (decision 0027) | The full verification; the choice of command, in the entry test |
| 1.2.0 | Released | **The clock, with a yes**<br>· At the end of its setup, a scheduled task that runs what is due today, on weekdays at 7:00 as a proposal (decision 0028)<br>· In Cowork, an app task; in Claude Code, the computer's scheduler; in both, only with an explicit yes<br>· The task only processes and writes to the state; it sends nothing<br>· Each agent's clock command, correctly named on the family page: it said share-findings | The full verification; the clock, in the version test |
| 1.3.0 | Released | **Faster and lighter**<br>· The clock by the short path: if nothing is due, the engine records the run in a single call (decision 0032)<br>· The reports that present what the engine already calculated run on a smaller model<br>· Rostrum says how many tokens each agent uses, command by command: this organisation's, only with a yes, and the tests' | Round 3 with Ofelia and all her commands on banking: 50 of 50 signals and 51 of 51 data points, none extra |
| 1.5.0 | Released | **Mexico, Peru and Chile**<br>· Three new offices, each with a country and an industry: retail in Mexico, manufacturing in Peru and technology in Chile, with one control for the group<br>· The city by its short name: a room in «Las Condes, Santiago» is in person in Santiago de Chile | Round 4 in Mexico, Peru and Chile: 118 of 118 signals, 148 of 148 data items and no control with a signal |
| 1.6.0 | Released | **Panama**<br>· An entity in banking in Panama, with every signal seeded, run by Ofelia | Round 5 in Panama: 40 of 40 signals and 41 of 41 data items |
| 1.7.0 | Released | **Brazil, in Portuguese**<br>· A manufacturing office in Brazil, in Portuguese —the Outlook calendar on São Paulo time, the email, the sessions, the minutes and the itinerary—, with every signal seeded, run by Ofelia | Round 6 in Brazil, in Portuguese: 39 of 39 signals and 41 of 41 data items |
| 1.8.0 | Released | **Travel expenses**<br>· Ofelia compares each travel expense with its concept's limit in the travel policy and looks for its receipt<br>· The expense-check command, with its expense-record skill; ea-setup asks for the policy limits | The engine against the key of the material's offices, with seeded expenses; focused round with the agents |
| 1.9.0 | Released | **The report in English**<br>· With report.language set to en, the engine writes the report in English: the text, the tables, the signal names and the statuses. Signals, amounts and keys do not change language<br>· The setup takes the language from the conversation and states it in the summary; it is not one more question | The material evaluations in English, identical to Spanish (tests/idioma.py), and a round with the session in English |
| 2.0.0 | Released | **English instructions as the single source**<br>· Ofelia's commands and skills, in English as the single source: one file per skill, no copies per language; Ofelia answers in the person's language<br>· A single engine call per report: one context step less in each command<br>· Every Criterio agent's entry, in English, tested with the 44 requests in Spanish | Round 9: banca in Spanish with every working command, banca with the session in English and the Colombian control, every expected signal and none extra; the entry test, all 44 requests right |
| 2.1.0 | Released | **Help in both languages**<br>· The «/» menu describes each of Ofelia's commands in Spanish and in English<br>· The terms are shown and accepted in the person's language<br>· The instructions are in Spanish again: Ofelia replies and reports in the language of whoever writes to her | The 107 gates; CISO round 15 tested an English session on the Spanish instructions: 10 of 10 signals, none extra |
| Increment 13 | Next | **Board meetings in Claude Meetings**<br>· The transcript and notes of a meeting in Claude Meetings, as one more document of the session: Ofelia takes each agreement with its owner and date, and follows it until it closes<br>· It is built once Claude Meetings —in beta since 12 November 2026, for Google Meet and on the Team and Enterprise plans— can export the transcript, and it is tested on a real export | A round with Ofelia on sessions with their Claude Meetings transcript |

<!-- /hoja de ruta -->

## The family's eight skills

<!-- ea:skills-familia · generado por scripts/familias.py; no se edita a mano -->
Eight skills, all of them Ofelia's.

| Skill | Ofelia |
|---|:--:|
| `commitment-tracking` | ● |
| `correspondence-record` | ● |
| `decision-brief` | ● |
| `ea-intake` | ● |
| `expense-record` | ● |
| `meeting-record` | ● |
| `minutes-draft` | ● |
| `travel-record` | ● |
<!-- /ea:skills-familia -->

## Status

**Ofelia is built and can be installed today**, with the same debt as the other families, which is
better not hidden: **the engine and the agent's extraction are tested on synthetic material, not on
a real executive's office.**

<!-- ea:estado · generado por scripts/familias.py; no se edita a mano -->
| Agent | Installs as | Its test |
|---|---|---|
| **Ofelia** · Executive assistant | `criterio-assistant` · 12 commands, 8 skills | The engine, tested; with the agent, every office in the material, up to round 6 · [results](../../tests/criterio-assistant/RESULTADOS.md) |
| **Rostrum** · the portal | `criterio-server` · 3 commands, for every family | — |

Tests use synthetic material built on real company information, anonymised before processing: no name, identifier, figure or personal data that could identify a company or a person is kept or published. What is published from each test is its results, without data.
<!-- /ea:estado -->

Travel —itineraries against the calendar— and each provider's exports come in increment 2; the first use
on a specific executive's office, after that. The decisions still open, in the
[design](DISENO.md#open-decisions).
