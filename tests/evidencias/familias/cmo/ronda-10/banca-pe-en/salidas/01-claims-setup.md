# /criterio-claims:claims-setup mercadeo/20603335551-banco-altiplano-sintetico

Lucía is set up for Banco Altiplano Sintético (20603335551), and the first claim check for 2026-10 is done. The engine found 20 signals in total. The 6 claim-check signals are below. The other 14 were counted by the engine but not shown in the claim-check report.

**What I assumed (nobody was available to answer):**
- **Country and currency:** I set Peru (PE) and PEN, inferred from the 11-digit ID and the folder name. The tariff file states no currency.
- **Period:** 2026-10.
- **Tolerances:** 5 % on budget and 2 % on results, from the advertising policy.
- **Report language:** English.
- **Rostrum publishing:** on.
- **Folder marker:** I did not leave `_CRITERIO_MERCADEO.txt` in the folder.
- **Scheduled daily check:** not created, because it needs an explicit yes. You can run `/criterio-claims:claims-wake` by hand.
- **Terms:** version 1.6 recorded as accepted by José Francisco Ñáñez on 2026-11-25. The receipt is in `.criterio/terminos/` as `aceptacion-criterio-claims-1.8.0-2026-11-25` (.md and .pdf).

**Claim check:** I recorded 14 claims from the 14 pieces and 4 promotions. These are the 6 claim-check signals:
- **No support in the supports folder:** P-03 ("9 of 10 clients recommend us"), P-12 ("attention in under 5 minutes") and P-13 ("more than 500 points of service").
- **Comparative claim without its source or date in the piece:** P-02, P-22 and P-23.

Whether each support is enough is for legal to decide.

**Other signals in the engine total:**
- 3 promotions with missing terms.
- 3 pieces published without approval.
- 3 pieces from content creators not identified as advertising.
- 3 contact bases without consent.
- 1 published price that differs from the tariff.
- 1 published price with no rate.

Those come from `compute`, but I did not read them out individually.

**Files:** the claim record is at `estado-mercadeo/20603335551-banco-altiplano-sintetico/piezas/2026-10/ficha.json`. The report is `reporte-claim-check.md` in the same folder, and the run is registered in `corridas/salida-claims-setup.md`. The configuration is `.criterio/piezas/20603335551/config.json`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.