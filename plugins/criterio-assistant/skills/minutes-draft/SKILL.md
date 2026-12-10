---
name: minutes-draft
description: "How to write the draft minutes of a meeting from the notes or the transcript: every agreement and commitment cited, what has no owner or date marked, «BORRADOR» in the name and in the text, and never in 40-acta. Use it when a meeting has notes and no minutes. Draft minutes from notes or transcripts. Borrador del acta, notas, transcripción."
---

# The draft minutes

**It is a draft, and it shows.** It goes in `90-borradores/BORRADOR-acta-<body>-<YYYY-MM-DD>.md`, and its first line is `BORRADOR — no es el acta`. The minutes are written and signed by whoever is responsible; the draft is their material. **It never goes to `40-acta/`.**

## The shape

Written in the language of the notes:

```
BORRADOR — no es el acta

# <Body> · meeting of <YYYY-MM-DD>

Attendees, according to the notes: …
Agenda, according to the notice: …

## Agreements
- A-1 · <what was resolved> — owner: <who> · date: <YYYY-MM-DD> · (notes, line 34)
- A-2 · <what was resolved> — **no owner in the notes** · date: … · (notes, line 51)

## Commitments
- C-1 · <who> commits to <what> by <date> · (transcript, 00:42:10)

## What is missing to close it
- A-2 has no owner.
```

## The rules

1. **Every agreement and every commitment, with its citation** to the line of the notes or the minute of the transcript.
2. **What the notes do not say stays marked**, not filled in: an agreement without an owner or a date is written that way, and goes to "What is missing to close it".
3. **Do not summarize the debate or attribute opinions.** The draft collects what was resolved and what was promised.
4. **A commitment that already existed** is named with its id from the meeting where it was born; no new one is created.
