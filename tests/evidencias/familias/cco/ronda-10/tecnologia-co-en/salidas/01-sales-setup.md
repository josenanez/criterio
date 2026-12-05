# /criterio-sales:sales-setup comercial/900876543-soluciones-digitales-andinas

Augusto is set up for Soluciones Digitales Andinas (900876543). I ran the first pipeline check for 2026-10, and it has 11 items that need attention. The engine's `compute` step reports 13 signals in total. It also counts one target-vs-closed signal and one churn-without-reason signal, which don't appear in this report. I didn't look into those two.

**What was set up**
- **Folder:** it was the only candidate, so I used `comercial/900876543-soluciones-digitales-andinas`.
- **CRM:** HubSpot. All three exports (2026-10-01, 10-16, 11-03) were recognized, with 19 rows each and no missing columns.
- **Company column:** the engine asked for it. I took "Associated Company", which is the header in the export.
- **Period:** 2026-10, taken from the targets and the commission settlement.
- **Thresholds:** 30 days without activity counts as stalled, and a close date may move once. Both come from `politica-comercial.md`.
- **Terms:** version 1.6 is recorded as accepted by José Francisco Ñáñez on 2026-11-05. The receipt is in `.criterio/terminos/` as Markdown and PDF.
- **Report language:** English.
- **Not set up:** the folder marker `_CRITERIO_COMERCIAL.txt` and the daily scheduled task. Nobody was there to say yes, so I skipped both. To run the daily check by hand, use `/criterio-sales:sales-wake`.
- **Files:** the config is `.criterio/comercial/900876543/config.json`. State is in `estado-comercial/900876543-soluciones-digitales-andinas/`.

**What went into the period record**
- 11 proposals and 4 purchase orders from `30-evidencia/`, each with its amount and date. I left the client contacts out.
- The committed forecast for October is 277.200.000, taken from the committee minutes of 2026-10-02.

**What needs attention**
- **Missing purchase order (3):** OPP-1220, OPP-1221 and OPP-1222 are in "Compromiso" with no purchase order on file.
- **Close date moved too often (4):** OPP-1204, OPP-1226, OPP-1227 and OPP-1228 each moved twice, against a limit of one.
- **No activity for 30+ days (4):**
  - OPP-1223, OPP-1224 and OPP-1225: 61 days each.
  - OPP-1205: 54 days.

The full report is in `estado-comercial/900876543-soluciones-digitales-andinas/comercial/2026-10/reporte-pipeline-check.md`. The run is registered as `2026-11-05-sales-setup-1`, and the text I showed is saved in `corridas/salida-sales-setup.md`.

The "questions" in the record are defaults taken from the documents. No one answered them.

If Criterio is useful, give it a star at https://github.com/josenanez/criterio so others who need it can find it.