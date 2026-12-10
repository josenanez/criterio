---
name: decision-brief
description: "How to build the record of a body's pending decision: the decision as the material words it, the options the documents bring with their cited evidence, what is still unknown and the date that sets the deadline, without ranking them or recommending. Use it when preparing a meeting or when the material raises an item that asks for a decision. Decision brief, board pack, options. Ficha de decisión, paquete de junta, opciones."
---

# The record of a decision

It goes in the record of the meeting where it was raised, in `decisions`:

```json
{
  "id": "D-1",
  "decision": "Provider of the backup data center",
  "source": "organos/comite/2026-10-01/20-material/propuesta.pdf",
  "options": [
    {"option": "Renew with the current provider", "evidence": [{"archivo": "…/20-material/propuesta.pdf", "pagina": 3}]},
    {"option": "Run a tender", "evidence": [{"archivo": "…/20-material/comparativo.xlsx", "fila": 4}]}
  ],
  "missing": ["The second provider's price offer is not in the folder"],
  "deadline": "2026-11-02",
  "deadline_source": "…/20-material/propuesta.pdf, página 1: «the offer expires on November 2»",
  "status": "pending"
}
```

Keep each value in the language of the document it comes from.

## The rules

1. **The options are the ones the documents bring**, in the order they appear. Do not invent one nobody raised.
2. **Each option with its cited evidence.** An option with no document supporting it carries an empty `evidence`, and shows that way in the pack.
3. **Do not rank them or say which one is better.** No `rank`, no `recommended`, no "the best", no "the most convenient": the engine rejects the record that brings it. There are four reasons (ADR 0012): Ofelia only knows what is written; that an option is the best cannot be graded against an answer key; if she proposed what to agree on, she would later be measuring her own proposal; and in a supervised entity a recommendation needs an owner who answers for it.
4. **What is still unknown** is what the material does not answer and the decision needs. It is stated, not assumed. What the documents already say —when it is decided, who decides, that the minutes postponed it— does not go in `missing`: it goes in its field or in the citation.
5. **The deadline is the date a document sets**, with its citation. If none sets one, `deadline` stays empty. The engine calculates how many days are left.
6. **A decision taken** (`status: decided`) is so because the signed minutes say so, with their citation.
7. **The decision is cited where the material words it**, in `source`; the minutes that postpone or take it are cited separately. **Every citation is relative to the office folder and points to a line**: `<file>, line N`, or `<file>, item N` if the document numbers the list (`línea N` and `punto N` work too). You may add the quoted text in « » after it, but it does not replace it: "Commitments, first item" does not say which line it is.
