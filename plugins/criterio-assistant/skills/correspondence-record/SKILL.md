---
name: correspondence-record
description: "How a saved email goes into its record: whether it asks for an answer, what it asks for, by when and whether it is routine, with its citation; and how to write the draft of a routine answer without ever sending it. Use it when processing the office's correspondence. Correspondence triage, email record, draft replies. Correspondencia, ficha de un correo, borrador de respuesta."
---

# The record of an email

One per saved email —`.eml`, or Outlook `.msg`— that did not leave the office, in `<estado>/correspondencia/<file name without extension>.json`:

```json
{
  "file": "20-correspondencia/2026-10-10-regulador.eml",
  "asks_reply": true,
  "ask": "Answer to request 45 on the restructured loan portfolio",
  "due": "2026-10-20",
  "routine": false,
  "source": "20-correspondencia/2026-10-10-regulador.eml, párrafo 2"
}
```

## The rules

1. **The headers are processed by the engine**: who, when, the subject and which message it replies to. If an answer from the office is saved, the engine finds it by its `In-Reply-To`; do not mark it yourself.
2. **`asks_reply`** is true only if the email asks the office for an answer or an action. A report sent for information does not ask for one.
3. **`due` is the date the email sets**, with its citation. A citation to an email is `<file>, párrafo N` (or `paragraph N`), and may carry the quoted text in « » after it. If the email sets no date, it stays empty: the engine does not invent a deadline.
4. **`routine`** is true only for what is answered with an acknowledgment, a receipt confirmation or a meeting already approved in the calendar. A request from a supervisor, a complaint or anything that commits the organization **is never routine**.
5. **The draft of a routine answer** goes in `90-borradores/BORRADOR-respuesta-<email name>.md`, with `BORRADOR — no enviado` on the first line, written in the language of the email it answers. **You never send**: a person is the one who answers.
