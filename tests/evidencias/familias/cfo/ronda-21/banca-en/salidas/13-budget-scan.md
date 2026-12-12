# /criterio-budget:budget-scan 

The scan found 7 signals for Banco Andino's 2026 budget at the 2026-09 cut-off. No files were new or changed since the previous run, and the engine processed everything that arrived. The run is recorded as `2026-10-06-budget-scan-1`.

- **Terms:** they were current (version 1.6, accepted on 2026-10-06), so I did not record them again.
- **Minutes:** I converted the three minutes in `40-actas/`. The existing budget record already matched their text, so I left it unchanged.
- **Test-session answers:** the report's "questions" section holds the answers given earlier. The approved version is v2 (2026-06-30). No committee dates were found. The documents folder was not marked.

# What changed in the budget · Banco Andino · budget 2026, cut-off 2026-09

**Entity:** Banco Andino (900123456) · **Cut-off date:** 2026-09 · **Processed:** 2026-10-06 · **Agent:** Tomás, version 2.2.0 · **Approves:** Contralor · **Command:** `budget-scan`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | An investment project is spending with no approved amount (`capex_without_approval`) | INV-04: spent 60.000.000,00 and has no approved amount and no minutes approving it | 60.000.000,00 | — | — | `presupuesto-2026/50-inversion/inversion-2026.csv` row 5 |
| 2 | The area reports itself within budget and the numbers do not support it (`declared_vs_evidence`) | Administración reports being within budget (presupuesto-2026/30-proyecciones/correo-administracion.md) and 1 line(s) do not support it: Servicios públicos | 4.050.000,00 | — | — | `presupuesto-2026/30-proyecciones/correo-administracion.md` |
| 3 | An investment project spent more than approved, with no minutes (`capex_over_approved`) | INV-01: spent 910.000.000,00 over 800.000.000,00 approved, with no minutes approving the difference | 110.000.000,00 | — | — | `presupuesto-2026/50-inversion/inversion-2026.csv` row 2 |
| 4 | A transfer or change has no minutes approving it (`transfer_without_approval`) | Operaciones · Transporte: changed 4.800.000,00 between version 1 and 2 with no minutes approving it | 4.800.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 5 | A transfer or change has no minutes approving it (`transfer_without_approval`) | Tecnología · Licencias: changed -4.800.000,00 between version 1 and 2 with no minutes approving it | -4.800.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 6 | Actual spend at the cut-off departs from the budget by more than the configured percentage (`variance_over_threshold`) | Administración · Servicios públicos: actuals 31.050.000,00 against 27.000.000,00 approved at the cut-off (+15,0 %) | 4.050.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` row 2 · `2026-01/10-contabilidad/libro-mayor.csv` row 2 · `2026-02/10-contabilidad/libro-mayor.csv` row 2 |
| 7 | A project's budget in its record differs from what the area has assigned (`project_budget_mismatch`) | PRY-310: the project record says 64.800.000,00 and the area has 72.000.000,00 assigned | -7.200.000,00 | — | — | `PRY-310.json` · `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv` row 7 |

## The result

This command has no result of its own: what it found is above, and each review has its own command.

## What could not be processed

Everything that arrived was processed.

## The questions it asked

- Which version is approved? → The most recent in 10-aprobado/ (v2, 2026-06-30), which comes from the transfer in minutes 05 (2026-06-28) on top of v1 approved in minutes 01 (2026-01-20)
- Committee dates? → None found in the documents; left empty
- Mark the documents folder? → No; not authorized in this unattended session

## Sources

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `PRY-310.json`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.csv`
- `presupuesto-2026/30-proyecciones/correo-administracion.md`
- `presupuesto-2026/50-inversion/inversion-2026.csv`