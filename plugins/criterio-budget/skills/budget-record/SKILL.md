---
name: budget-record
description: "The budget record: what the agent extracts from written documents —approval and transfer minutes, what each area declares, the version a report uses, the committee's commitments— with their citation. Use it when processing minutes, an area's statement or the previous committee's minutes. Budget record, minutes, transfers, area statements. Ficha del presupuesto, actas, traslados."
---

# The budget record

One per entity and year: `<estado>/presupuesto/<YYYY>/ficha.json`. **The agent writes it and nobody else does**; the engine processes it and what it calculates goes to `resultados.json`.

## What it carries

```json
{
  "minutes": [
    {"type": "aprobacion", "version": 1, "date": "2026-01-20", "source": "presupuesto-2026/40-actas/acta-01-aprobacion.docx"},
    {"type": "traslado", "date": "2026-06-28", "source": "presupuesto-2026/40-actas/acta-05-traslados.docx",
     "movements": [{"from": {"area": "Comercial", "line": "Publicidad"}, "to": {"area": "Comercial", "line": "Eventos"}, "amount": 25000000}]}
  ],
  "area_statements": [{"area": "Comercial", "says": "dentro", "source": "presupuesto-2026/30-proyecciones/correo-comercial.eml", "date": "2026-09-30"}],
  "reports": [{"source": "informe-gerencia-septiembre.pdf", "budget_version": "1"}],
  "committee_commitments": [{"what": "Revisar el contrato de vigilancia", "owner": "Administración", "status": "abierto", "evidence": null, "source": "presupuesto-2026/40-actas/acta-06-comite.docx"}],
  "questions": [{"question": "¿Cuál es la versión aprobada?", "answer": "La 1, acta del 20 de enero"}]
}
```

The keys and the values `type`, `says` and `status` are the engine's and stay as shown; the rest is written as the document says it, in its language.

- **`minutes`**: each set of minutes with its type —`aprobacion`, `traslado`, `adicion`, `reduccion`—. The approval one says which version it approves; the transfer one, each movement with its source line, its destination line and its amount, as the minutes say it. The area and the line are written as in the budget.
- **`area_statements`**: what an area states about its budget —"we are within"—, with the citation. The engine checks it against the numbers and raises `declared_vs_evidence` if they do not support it.
- **`reports`**: the budget version a report uses, if it says so.
- **`committee_commitments`**: what the previous committee left assigned, with its status and the evidence that proves it.
- **`reviewed`**: a document from `30-proyecciones/` or `40-actas/` that you processed and that brings nothing for the record, with its `source` and the reason in `note`. Every document in those two folders ends up cited in some field: if not, the engine returns it in `record_issues` as an unextracted document.

## The rules

Every piece of data with its citation; a value the minutes do not state is not calculated; "not found" is a valid answer. If the report brings `record_issues`, fix the record and run it again.
