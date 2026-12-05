# /criterio-audit-plan:plan-setup auditoria/901777321-banco-andino-sintetico

I'm Prudencia. I set the audit plan beside the risk matrix and the audit universe. I don't decide what gets audited.

Setup for Banco Andino Sintético (tax ID 901777321, Colombia, COP) is done for period 2026-11, and the first record is built. Nobody could answer questions, so I took each answer from the documents. The report is in English.

**What I configured**
- **Folder:** `auditoria/901777321-banco-andino-sintetico`. It was the only candidate. I did not add the `_CRITERIO_AUDITORIA.txt` marker, because nobody could authorize it.
- **Methodology** (from the methodology PDF and the statute):
  - **Cycles:** Crítico and Alto every 12 months, Medio every 24, Bajo every 36.
  - **High risk:** Alto and Crítico.
  - **Priority:** Alta from 15, Media from 8, Baja from 1.
  - **Reschedules:** up to 2.
  - **Plan approver:** the audit committee, per the statute.
- **Last assessments:** the last risk assessment is 2025-09-15. The last external quality assessment ended 2021-03-31.
- **Rostrum publishing:** no. The state folder is `estado-auditoria/901777321-banco-andino-sintetico`.
- **Terms:** v1.6 accepted by José Francisco Ñáñez on 2026-11-24. The receipt is `.criterio/terminos/aceptacion-criterio-audit-plan-1.8.0-2026-11-24.md`, with a `.pdf` beside it.
- **Record:** minutes 07-2026 (15 July 2026) approve cancelling TR-05, Tesorería.
- **Daily check:** not created, because nobody gave an explicit yes. To run it by hand, use `/criterio-audit-plan:plan-wake`.

**Report** (the full report is at `estado-auditoria/901777321-banco-andino-sintetico/plan/2026-11/reporte-plan-coverage.md`)

The engine found 11 signals in total, and the report lists five of them under "What needs attention":
1. R-06, Pérdida de información de clientes, is rated Crítico and no engagement in the plan covers it.
2. U-03 Tesorería is past its 24-month cycle. The cycle expired on 2025-03-10, and the unit is not in the plan.
3. U-10 Canales físicos has no recorded engagement and is not in the plan.
4. The risk assessment behind the plan is 435 days old.
5. The plan does not consider fraud risk and does not say why.

I did not open the plan hours or the remaining signals, so I can't say what they are. Rerun the report or open `resultados.json` to see them.

What gets audited is decided by the chief audit executive with the board. This only says what is left uncovered.

I saved the run as `2026-11-24-plan-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.