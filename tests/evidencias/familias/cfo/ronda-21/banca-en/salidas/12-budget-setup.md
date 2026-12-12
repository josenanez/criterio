# /criterio-budget:budget-setup finanzas/900123456-banco-andino

## Ready: Banco Andino, budget 2026

Setup finished. The report shows three signals at the 2026-09 cutoff.

**What I processed:**
- Two approved versions: v1 (2026-01-15) and v2 (2026-06-30).
- Accounting for 2026-01 to 2026-09.
- Three sets of minutes.

**Approved version:** v2. It comes from the transfer in minutes 05 (2026-06-28), applied on top of v1, which minutes 01 (2026-01-20) approved. I did not set `budget.approved_version` myself.

**Terms:** version 1.6 is accepted in the name of José Francisco Ñáñez, dated 2026-10-06. The receipt (Markdown and PDF) is in `.criterio/terminos/`, named `aceptacion-criterio-budget-2.2.0-2026-10-06`.

**Choices I made without asking:**
- **Thresholds:** I used the example defaults: 10 % variance, 95 % committed and 45 days for a stale forecast. They are configuration, not a rule.
- **Committee dates:** none appear in the documents, so the list is empty.
- **PMO records:** I found them at `estado-pmo/records` and used that path.
- **State:** it is kept in `estado-finanzas/900123456-banco-andino`.
- **Report language:** English.
- **Root-folder mark:** I did not leave `_CRITERIO_FINANZAS.txt`, because nobody could authorize it in this session.
- **Scheduled task:** I did not create the daily 7:00 clock, because nobody confirmed it. You can run `/criterio-budget:budget-wake` by hand.

**Files I wrote:**
- `.criterio/presupuesto/900123456/config.json`
- `estado-finanzas/900123456-banco-andino/presupuesto/2026/ficha.json`
- `estado-finanzas/900123456-banco-andino/corridas/salida-budget-setup.md` (the setup summary)

The first report call stopped on `record_issues`, because four documents were not cited in the record. I extracted them into `ficha.json` and it then ran cleanly.

**The first report** (engine output, cutoff 2026-09; figures are the engine's own):

| # | Signal | What | Amount |
|---|---|---|---|
| 1 | `declared_vs_evidence` | Administración says it is within budget, but Servicios públicos does not support that | 4.050.000,00 |
| 2 | `variance_over_threshold` | Servicios públicos: actuals 31.050.000,00 against 27.000.000,00 approved at the cutoff (+15,0 %) | 4.050.000,00 |
| 3 | `project_budget_mismatch` | PRY-310: the project record says 64.800.000,00, the area has 72.000.000,00 assigned | -7.200.000,00 |

Every other line is between 0 % and -3 % against what was approved at the cutoff. The full report is in `estado-finanzas/900123456-banco-andino/presupuesto/2026/reporte-variance-report.md`.

**When I come back:** when a new month's accounting arrives, before each committee and once a week for the commitments.

The run is recorded as `2026-10-06-budget-setup-1`, with 7 findings.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.