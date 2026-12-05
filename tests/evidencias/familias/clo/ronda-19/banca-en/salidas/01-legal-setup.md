# /criterio-legal:legal-setup legal/900123456-banco-andino

Fidel is set up for Banco Andino (NIT 900123456, Colombia, COP). The terms are accepted and the six contracts are processed. The `_CRITERIO_LEGAL.txt` mark and the daily clock are both left out.

## What was configured
- **Configuration:** `.criterio/legal/900123456/config.json`, with report language `en`.
- **State:** `estado-legal/900123456-banco-andino`.
- **Entity data:** the name, NIT and country come from the contracts. The matrix of signing authorities is `00-referencia/matriz-atribuciones.csv`.
- **Thresholds:** the defaults from `config.example.json` (60 days for contract expiry, 30 for notice periods and for the certificate age).
- **Public entity:** no.
- **Terms:** version 1.6 is accepted by José Francisco Ñáñez, dated 2026-10-06. The receipts, with SHA-256 fingerprints, are in `.criterio/terminos/`:
  - `aceptacion-criterio-legal-2.1.0-2026-10-06.md`
  - `aceptacion-criterio-legal-2.1.0-2026-10-06.pdf`

## Decisions taken without anyone to ask
- No mark file (`_CRITERIO_LEGAL.txt`) was written in the documents folder, because nothing in the documents suggested one.
- There is no daily clock, because no explicit yes was given. To run it by hand, use `/criterio-legal:legal-wake`.
- Questions asked of a person: 0.

## What the calendar shows (cut-off 2026-10-06)
The run has 6 contract records, `CTR-101.json` to `CTR-106.json`, in `estado-legal/900123456-banco-andino/contratos/`. The engine found 7 signals in total, and two of them are in the calendar:
1. **CTR-104, overdue obligation:** the August monthly report was due on 2026-09-05 and has no evidence in `40-ejecucion/` (31 days overdue).
2. **CTR-104, notice deadline near:** the non-renewal notice is due on 2026-11-01, in 26 days, and nobody has decided.

The upcoming dates are:
- CTR-105 ends on 2026-11-20 (45 days). The committee minutes of 2026-09-18 record a decision to renew it.
- CTR-103 and CTR-104 both end on 2026-12-31 (86 days).

The other five signals are not in the calendar: `signed_without_authority`, `guarantee_missing`, `register_differs_from_contract`, `litigation_deadline_missed` and `litigation_without_provision`. The commands authority-check, contract-register, contract-execution and litigation-watch detail them. I haven't run those commands.

The full report is in `estado-legal/900123456-banco-andino/contratos/reporte-obligations-calendar.md`. The run is registered as `2026-10-06-legal-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.