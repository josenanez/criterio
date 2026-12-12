---
name: control-evidence-record
description: "How what only written documents bring is recorded in Alexis's period record: the evidence that a control operated, each access review and each third-party assessment, with its date and its citation. Use it when processing `10-controles/`, `20-accesos/` or `30-terceros/`. Control evidence record, access review, third-party assessment. Evidencia de controles, revisión de accesos, evaluación de terceros."
---

# Alexis's period record

One record per period, in `<estado>/seguridad/<YYYY-MM>/ficha.json`. The statement of applicability, the systems table, the third-party register and the risk register are not copied here: the engine processes them. Only what is not a table goes here.

```json
{
  "evidence": [
    {"control": "A.8.13", "date": "2026-09-30", "title": "September backup report",
     "source": "10-controles/A.8.13_informe-respaldos_2026-09.pdf, p. 1"}
  ],
  "access_reviews": [
    {"system": "Core banking", "date": "2026-07-15", "reviewer": "Head of security",
     "source": "20-accesos/revision-accesos_core-bancario_2026-07-15.pdf"}
  ],
  "third_party_assessments": [
    {"third_party": "Nube Andina S.A.S.", "date": "2026-03-10", "result": "with observations",
     "source": "30-terceros/evaluacion_nube-andina_2026-03-10.pdf, p. 4"}
  ],
  "reviewed": [{"source": "10-controles/borrador.docx", "motivo": "unsigned draft: not evidence"}],
  "questions": [{"question": "Are the security committee minutes from August or September?", "answer": "September",
                 "source": "conversation of 2026-10-15"}]
}
```

## How each one is decided

- **`evidence`**: one entry per document that shows a control **operated**. `control` is the number the statement of applicability gives it —the same one the file name starts with—. `date` is **the date the evidence covers**, not its file's date: a September backup report covers 30 September; minutes, the day of the meeting. An approved policy is not evidence that a control operated; neither is an unsigned draft: they go to `reviewed` with their reason.
- **`access_reviews`**: a system's access review with its date and who did it. The system is written as the systems table names it. A review without a date does not go here: it goes as a question.
- **`third_party_assessments`**: a third party's security assessment —its questionnaire, its audit report, its current certification— with its date and its result in the document's words. The third party is written as the register names it.
- **`reviewed`**: what was looked at and does not go, with its reason. That way the engine does not ask for it again. **What the engine excludes —credentials, keys and backups— does not go here**: it was not looked at, and `seguridad.py excluidos` already lists it, which is what the report cites (CISO-3).
- **`questions`**: what the person was asked and what they answered. A question without an answer carries `"answer": null`.

## What never goes

- A password, a key, a token or a fragment of a backup, even if it appears in a document.
- A date the document does not state, or a control the document does not name.
- A rating of the control's maturity.
