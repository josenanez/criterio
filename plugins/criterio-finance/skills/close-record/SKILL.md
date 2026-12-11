---
name: close-record
description: "The close record: what the agent extracts from written documents —the declared status, requests that arrived by email or in Word, Honduras invoices, the questions it asked— with their citation. Use it when recording a statement about the status of the close, an auditor's request outside the table, an invoice with a CAI or the person's answers. Close record, declared status, audit requests, CAI invoices. Ficha del cierre, estado declarado."
---

# The close record

One per entity and period: `<estado>/cierre/<YYYY-MM>/ficha.json`. **The agent writes it and nobody else does.** The engine processes it and does not rewrite it; what it calculates goes to `resultados.json`, which the agent does not touch. That way each piece of data has a single writer.

## What it carries

```json
{
  "declared": {"status": "cerrado", "source": "2026-09/50-auditoria/correo-cierre.eml", "date": "2026-10-07", "by": "Contralor"},
  "audit_requests": [
    {"id": "R-07", "request": "Detalle de partidas conciliatorias de más de 90 días", "date": "2026-10-02",
     "due": "2026-10-09", "owner": "Tesorería", "status": "", "source": "2026-09/50-auditoria/requerimientos/carta-auditor.docx"}
  ],
  "invoices": {
    "08019002265431:000-001-01-00000120": {"number": "000-001-01-00000120", "cai": "3E5A1C-7B2D90-4F11A8-0C6E3B-92D4F7-11",
      "authorized_range": {"from": "000-001-01-00000001", "to": "000-001-01-00000500"}, "issue_deadline": "2026-12-31",
      "date": "2026-09-15", "issuer_rtn": "08019002265431", "customer_rtn": "08019010017725",
      "taxable": 10000.00, "isv": 1500.00, "total": 11500.00, "source": "2026-09/30-facturacion/recibidas/fr-000-001-01-00000120.pdf"}
  },
  "questions": [{"question": "¿Cuál es el periodo que se está cerrando?", "answer": "2026-09"}]
}
```

Values are recorded as the document writes them, in its language.

- **`declared`** is what someone states about the status of the close, with the citation of the document and its date. It is recorded as is: "cerrado", "en curso", "pendiente de ajustes", "closed". If nobody declared it, the field is left out. A statement is not evidence: the engine compares it against the open signals and, if it says closed and there are signals, raises `declared_close_vs_evidence`.
- **`audit_requests`** are the requests that do not come in the auditor's table. Each one with its id, the request, the date, the due date if it says one and the citation.
- **`invoices`** are the Honduras invoices, which have no XML (decision 0024). One per document in `<YYYY-MM>/30-facturacion/emitidas/` and `recibidas/`, with the issuer's RTN and the sequential number as the key —two suppliers can have the same number—, and the data as the invoice prints it: the CAI, the authorized range (`from` and `to`), the issue deadline, the issue date, the RTN of the issuer and of the customer, the taxed subtotal (`taxable`), the ISV and the total. Amounts go as numbers, without the currency symbol. In the other countries the field is left out: the engine processes the XML.
- **`questions`** are the questions you asked in the run and the answer you took. The report shows them.

## The rules

- **Every piece of data with its citation**: the document's path relative to the entity's folder.
- **A date nobody stated is not calculated.** "This week" is not a date: the field stays empty.
- **"Not found" is a valid answer.** A field without data is not filled in to make the record look complete.
- If the report returns `record_issues`, the record went against these rules: fix it and run it again.
