# /criterio-treasury:treasury-scan 

Terms are current. The inventory shows no new, changed, deleted or unreadable files (76 in total). Period analysed: 2026-09.

# What changed in treasury · Banco Andino · period 2026-09

**Entity:** Banco Andino (900123456) · **Cut-off date:** 2026-09-30 · **Processed:** 2026-10-06 · **Agent:** Áurea, version 2.2.0 · **Approves:** Contralor · **Command:** `treasury-scan`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | A scheduled payment lacks the approvals the policy requires for its amount (`payment_without_approval`) | payment P-4 to Contratista de obra for 30.000.000,00: 1 of the 2 approvals the policy requires | 30.000.000,00 | — | — | `2026-09/60-tesoreria/programa-pagos.xlsx` row 5 · `00-referencia/politica-tesoreria.csv` row 5 |
| 2 | The balance of an account or of consolidated cash falls below the minimum the policy sets (`cash_below_minimum`) | andino-1101: balance 13.273.400,00 COP, below the minimum of 16.928.080,00 | 3.654.680,00 | — | — | `2026-09/20-bancos/andino-1101/extracto.xlsx` row 17 · `00-referencia/politica-tesoreria.csv` row 2 |
| 3 | A payment received is not applied to any invoice or obligation (`payment_unidentified`) | payment R-05 of 2026-09-27 for 300.000,00 is not applied to any invoice | 300.000,00 | — | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` row 6 |
| 4 | A debt-contract ratio, calculated from the trial balance Clara closes, crosses its limit or comes within the margin of it (`covenant_at_risk`) | Crédito de tesorería · Razón corriente: 3.07 against the limit >= 2.92 (at risk), from the balance sheet of 2026-09 | — | — | — | `00-referencia/covenants.csv` row 2 |
| 5 | A promise to pay fell due and what was paid does not cover it (`promise_broken`) | 11001 promised to pay 2.400.000,00 on 2026-09-20 and paid 0,00 | 2.400.000,00 | — | 16 | `2026-09/60-tesoreria/recaudo/gestiones.csv` row 4 |

## The result

This command has no result of its own: what it found is above, and each review has its own command.

## What could not be processed

Everything that arrived was processed.

## The questions it asked

None in this run.

## Sources

- `00-referencia/covenants.csv`
- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-1101/extracto.xlsx`
- `2026-09/60-tesoreria/programa-pagos.xlsx`
- `2026-09/60-tesoreria/recaudo/gestiones.csv`
- `2026-09/60-tesoreria/recaudo/recaudos.csv`

The run is recorded as `2026-10-06-treasury-scan-1`, with 5 findings.

The engine reported the terms as current, so I did not record a new acceptance. I took 2026-09 as the period because it is the latest one in the inventory.