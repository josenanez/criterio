---
name: meeting-record
description: "How what a body's meeting says goes into its record: the agenda, the agreements with their owner and date, the commitments with their history and the pending decisions, every piece of data with its citation. Use it when processing a notice, notes, a transcript or signed minutes. Meeting record, board minutes, agreements, commitments. Ficha de sesión, acta, acuerdos, compromisos, junta, comité."
---

# The record of a meeting

One record per meeting of a body, in `<estado>/reuniones/<body>-<YYYY-MM-DD>.json`. The body is the name of its folder in `organos/`; the date, that of the meeting's folder. **What the document does not say is left empty**: an owner or a date nobody wrote is not filled in from context. The engine validates the record and says what it is missing (`record_issues`).

## The fields

```json
{
  "organ": "junta",
  "date": "2026-09-24",
  "source": "organos/junta/2026-09-24/40-acta/acta.pdf",
  "agenda": [{"item": "Approval of the financial statements", "source": "…/10-convocatoria/orden-del-dia.md, item 2"}],
  "agreements": [
    {"id": "A-1", "what": "Approve the August financial statements", "who": "Finance vice presidency",
     "due": "2026-10-15", "source": "…/40-acta/acta.pdf, item 2"}
  ],
  "commitments": [
    {"id": "C-1", "who": "Risk management", "what": "Present the loan portfolio report",
     "due_date": "2026-10-20", "original_due_date": "2026-10-06",
     "reschedules": [{"due_date": "2026-10-13", "source": "…/2026-10-01/40-acta/acta.pdf, item 4"},
                     {"due_date": "2026-10-20", "source": "…/2026-10-08/40-acta/acta.pdf, item 3"}],
     "state": "open", "evidence": null, "source": "…/40-acta/acta.pdf, item 5"}
  ],
  "decisions": [ "…with decision-brief…" ]
}
```

Keep each value in the language of the document it comes from.

## Agreements and commitments

- **Every citation is relative to the office folder** —`organos/junta/2026-09-24/40-acta/acta.md`, without the office folder in front— and **points to a line**: `<file>, line N`, or `<file>, item N` if the document numbers the list (`línea N` and `punto N` work too). You may add the quoted text in « » after it, but it does not replace it: "Commitments, first item" does not say which line it is.
- **An agreement** is what the body resolved. It carries `who` and `due` if the minutes say them; if not, they stay empty and the engine raises `agreement_without_owner` or `agreement_without_date`. **Do not fill them in.**
- **A commitment** is what someone promised to deliver. **It belongs to the minutes where it was born**: if a later meeting moves it, no new one is created; the new date is added to the original's `reschedules`, with the citation of the minutes that moved it, and `due_date` becomes the current one. Apply **commitment-tracking**.
- **Met** (`state: met`) only with a document that supports it, cited in `evidence`. Someone saying in the meeting that it is done does not meet it. **Before leaving open a commitment whose date has passed, look for its evidence** in the material of the same body's meetings (`20-material/`) and in the folder of the meeting where it was born: a document that says it was delivered, and when, meets it; cite it in `evidence`. If there is none, it stays open and the engine says so.
- **Project commitments are Samuel's.** If the minutes mention one, do not copy it: the engine cites them from his record.

## The minutes, only the signed ones

The record's agreements and commitments come from the signed minutes in `40-acta/`. The notes or the transcript produce the draft (**minutes-draft**), not the record. If there are only notes, the record carries the agenda and the decisions, and the agreements wait for the minutes.
