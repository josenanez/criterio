---
name: ea-intake
description: "Which documents Ofelia processes in an executive's office, where each one goes, what the code processes directly and what the agent extracts to the record. Use it when going through the office folder, when receiving a calendar export, a saved email, an itinerary, a notice, notes or minutes, or when explaining where a file goes. Executive office document intake, folder structure. Oficina del ejecutivo, carpetas, agenda, correspondencia, actas."
---

# The documents of the executive's office

## Two kinds of document, two ways to process them

**What has a format is processed by the code.** The calendar exported as `.ics` —events, recurrences, exceptions and time zones, as Outlook and Google Calendar export them— and the headers of every email saved as `.eml` or Outlook `.msg` —who, to whom, when, the subject and which message it replies to— are processed by `asistente.py`. They are not transcribed or interpreted: an event the code cannot process is declared, not guessed.

**What only a written document brings is extracted by the agent to the record.** The notice and the agenda, the notes or the transcript, the signed minutes with their agreements and commitments, the material that raises a decision, the body of an email that asks for something, the flights of an itinerary. It is converted with `asistente.py convertir` and recorded with its citation: each meeting's record with **meeting-record**, each decision's with **decision-brief**, each email's with **correspondence-record**, each trip's with **travel-record**.

## Exports, not accounts

Ofelia does not connect to the mailbox or the calendar. She processes what the office exports: the calendar as `.ics`, with the export date in the name (`agenda-YYYY-MM-DD.ics`), the emails saved as files, one per message, and the itineraries of each trip. A direct connection is a separate decision, with its own privacy review.

## What she never touches

The original minutes, calendars and emails are not edited. Ofelia only writes in her state, in `.criterio/direccion/` and in `90-borradores/`, and every draft carries «BORRADOR» in the name and in the text. A draft that shows up in `40-acta/` is not the minutes: the engine says so.

The folders excluded in the configuration are not processed, and every report names them.

<!-- ea:intake · generado por scripts/familias.py; no se edita a mano -->
Recommended, not mandatory: the engine processes the folder as it is, and the inventory says which file is out of place and where it would go (ADR 0007). Each meeting has a single place, its folder in `organos/<órgano>/<AAAA-MM-DD>/`: Ofelia processes its notice, its material, its notes and its signed minutes.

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
<!-- /ea:intake -->
