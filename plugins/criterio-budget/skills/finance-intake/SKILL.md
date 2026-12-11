---
name: finance-intake
description: "Which documents the CFO family processes, where each one goes, what the engine processes directly and what the agent extracts to the record. Use it when going through an entity's folder, when receiving a new document, when explaining where a file goes or when an export does not bring the expected columns. Finance document intake, folder structure, ERP exports. Documentos financieros, carpetas, exportaciones del ERP."
---
<!-- COPIA · la fuente es plugins/criterio-finance/skills/finance-intake/. La escribe scripts/sincronizar.py y no se edita aquí. -->

# The finance area's documents

## Two kinds of document, two ways to process them

**The engine processes tables and invoices directly.** Trial balance, general ledger, subledgers, bank statements, close checklist, the auditor's request index, the budget and its versions, commitments and forecasts arrive as exports in `.csv` or `.xlsx`; electronic invoices, as XML from the DIAN, the SRI or the SUNAT. None of that is transcribed or summarized: `finanzas.py` processes it with its source row, which is the citation.

**The bank statement can also arrive as a PDF**, as the bank delivers it. The engine processes it directly if the PDF has text, and each item is cited to the PDF and its row. Do not transcribe it to the record. If it is a scan without text, the engine leaves it in what was not processed: ask the person for the statement export in Excel or CSV from online banking.

**What only a written document brings is extracted by the agent to the record.** The status someone declares ("September is closed"), approval or transfer minutes, an auditor's request that arrived by email, what an area says about its budget. It is converted with `finanzas.py convertir` and recorded in the record with its citation. The code does not invent or infer it.

## An export's columns

The engine recognizes columns by their name —`cuenta`, `debito`, `credito`, `saldo_final`, `fecha`, `tercero`, `documento`, `comprobante`, `centro_costo`, `valor`— and by their most common variants (`debe`, `haber`, `nit`, `asiento`…). When an export calls them something else, the engine says which ones are missing. **Do not guess**: ask the person what the column is called in their ERP and record it in `columns` in the configuration, by table (`trial_balance`, `ledger`, `bank_statement`, `bank_book`, `subledger`, `checklist`, `audit`, `budget`, `budget_map`, `commitments`, `forecast`).

Numbers arrive with a decimal comma or point; dates in ISO, `dd/mm/yyyy` or as an Excel serial number. The engine normalizes them; a value it cannot process, it reports.

## The recommended structure

<!-- cfo:intake · generado por scripts/familias.py; no se edita a mano -->
Recommended, not mandatory: the engine processes the folder as it is, and the inventory says which file is out of place and where it would go (ADR 0007). The period's books have a single place, `10-contabilidad/`: Clara closes them, Tomás takes the actuals from there and Áurea calculates the covenants there.

One folder per entity, with its tax id at the start of the name: `900123456-entity-name`. Inside it, what the organisation provides once, one folder per accounting period and one per budget year.

```
finanzas/
└── <entidad>/
    ├── 00-referencia/
    ├── <AAAA-MM>/
    │   ├── 10-contabilidad/
    │   ├── 20-bancos/
    │   ├── 30-facturacion/
    │   ├── 40-soportes/
    │   ├── 50-auditoria/
    │   ├── 60-tesoreria/
    │   └── 70-operaciones/
    └── presupuesto-<AAAA>/
        ├── 10-aprobado/
        ├── 20-compromisos/
        ├── 30-proyecciones/
        ├── 40-actas/
        └── 50-inversion/
estado-finanzas/
```

**`<entidad>/`** · What the organisation provides once

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The chart of accounts with each account's nature, `checklist-cierre.xlsx` in the defined model, and the mapping of accounts to cost centres and budget lines; for Áurea, the treasury policy, the signing-authority matrix, the debt register and the covenants; for operational reconciliation, `responsables-cuentas` for suspense accounts and `tarifas-adquirentes` with the agreed fee. | Clara, Tomás, Áurea |

**`<AAAA-MM>/`** · One accounting period, numbered in the order the close is worked

| Folder | What goes in | Agent |
|---|---|---|
| `10-contabilidad/` | Trial balance and general ledger exported from the ERP, and `auxiliares/` with one file per account; budget execution comes from here too | Clara, Tomás |
| `20-bancos/` | One folder per account, `<bank>-<last 4 digits>`, with the statement and the book ledger | Clara, Áurea |
| `30-facturacion/` | `emitidas/` and `recibidas/`, with the DIAN (F-01), SRI (F-04), SUNAT (F-13), SII (F-16) or SAT (F-19) XML | Clara |
| `40-soportes/` | The evidence for each checklist task —minutes, emails, signed reconciliations—, with the task id at the start of the name | Clara |
| `50-auditoria/` | The auditor's `requerimientos/` (requests) and `respuestas/` (answers) | Clara |
| `60-tesoreria/` | The payment schedule with who approved each payment, and the cash flow projected to period end; `recaudo/` with payments received, their application, receivables at cut-off and collection actions | Áurea |
| `70-operaciones/` | `interfaces/<interface>/` with the core file and what was posted, by batch (ACH, clearing, ATMs, agents, cards); `adquirentes/<acquirer>/` with sales and settlement | Clara |

**`presupuesto-<AAAA>/`** · One budget year

| Folder | What goes in | Agent |
|---|---|---|
| `10-aprobado/` | The approved budget and every version, with its date in the name | Tomás |
| `20-compromisos/` | Purchase orders and commitments exported from the ERP, with the cut-off date in the name | Tomás |
| `30-proyecciones/` | Each area's forecast, one per area and date | Tomás |
| `40-actas/` | Minutes of the budget committee, of approvals and of transfers | Tomás |
| `50-inversion/` | The year's capex: each project with approved, spent and the minutes of any additional amount | Tomás |

**`estado-finanzas/`** · What Clara, Tomás and Áurea write: the configuration, the records, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /cfo:intake -->

## What is never done

- **Moving, renaming or creating** anything inside the organization's documents. The structure is suggested; the inventory says where each file would go. The only exception is the root folder mark, `_CRITERIO_<…>.txt`, which is left only with the person's yes and which no inventory counts as a document (ADR 0011).
- **Writing the state inside the documents folder.** The state lives in `estado-finanzas/<entidad>/`.
- **Guessing the format** of a file that could not be processed: it is reported with what it is missing.
