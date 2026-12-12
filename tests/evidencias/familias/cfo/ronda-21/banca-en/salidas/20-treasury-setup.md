# /criterio-treasury:treasury-setup finanzas/900123456-banco-andino

## Ready: Banco Andino, treasury 2026-09

**What I looked at:** 2 accounts with a statement (andino-1101 and pacifico-1102). The payment schedule, the treasury policy and the debt register are all there.

**Terms:** José Francisco Ñáñez accepted version 1.6 on 2026-10-06. The receipt is in `.criterio/terminos/aceptacion-criterio-treasury-2.2.0-2026-10-06.md` and `.pdf`.

**Defaults I took, since nobody was there to answer:**
- **Folder:** the only candidate, `finanzas/900123456-banco-andino`.
- **Report language:** English.
- **Foreign-currency accounts:** none configured. The statements and the policy don't show any.
- **Thresholds:** the example values: 10% variance against forecast, 30 days to maturity, 10% covenant margin.
- **State folder:** `estado-finanzas/900123456-banco-andino`.
- **Root mark:** not left, because it wasn't authorized.
- **Daily clock:** not created. To run the check by hand, use `/criterio-treasury:treasury-wake`.

### Cash position, 2026-09 (cut-off 2026-09-30)

**One signal needs attention.** andino-1101 has a balance of 13.273.400,00 COP, below its minimum of 16.928.080,00. The shortfall is 3.654.680,00. The sources are `2026-09/20-bancos/andino-1101/extracto.xlsx` row 17 and `00-referencia/politica-tesoreria.csv` row 2.

**Consolidated cash:** 43.273.400,00.

| Account | Balance | Minimum | Projected | Deviation % |
|---|---|---|---|---|
| andino-1101 | 13.273.400,00 | 16.928.080,00 | 13.273.400,00 | 0,00 |
| pacifico-1102 | 30.000.000,00 | 14.000.000,00 | 30.000.000,00 | 0,00 |

Everything that arrived was processed, and the run asked no questions. The report is in `estado-finanzas/900123456-banco-andino/tesoreria/2026-09/reporte-cash-position.md`.

**Files written:**
- The configuration is at `.criterio/tesoreria/900123456/config.json`.
- What I showed you is saved in `estado-finanzas/900123456-banco-andino/corridas/salida-treasury-setup.md`.
- The run is recorded as `2026-10-06-treasury-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio. That is how others who need it find it.