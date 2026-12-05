# /criterio-risk-appetite:appetite-setup riesgos/901777333-banco-andino-sintetico

Severo is set up for Banco Andino Sintético (901777333), and the first limit-check report for 2026-10 is written. The run is registered, and all 14 documents were processed.

**What I set up**
- **Folder:** `riesgos/901777333-banco-andino-sintetico`. It was the only candidate and it's the one you gave. I did not create the `_CRITERIO_RIESGOS.txt` marker file, because nobody authorized it.
- **Period and deadlines:** the last closed period is 2026-10.
  - Exposure is reported within 10 days of the close.
  - The board reviews the declaration every 12 months.
  - Events are registered within 30 days, and the repeat-event window is 12 months.
  - Models are validated every 12, 24 or 36 months for high, medium and low risk.
- **Limit review months:** I left this unset. I couldn't open the limits table before the engine converted it, so the engine uses the declaration's 12 months.
- **Terms:** version 1.6, accepted by José Francisco Ñáñez on 2026-11-25. The receipt is `.criterio/terminos/aceptacion-criterio-risk-appetite-2.0.0-2026-11-25.md`, with a PDF beside it.
- **Other settings:** Rostrum publishing is on, and the report language is English.
- **Configuration:** `.criterio/apetito/901777333/config.json`.

**First ficha (2026-10)**
- The board last reviewed the declaration on 2025-08-28.
- The committee minutes of 2026-11-12 approve breaches of L-04 until 2027-01-31, L-06 until 2027-02-28 and L-07 until 2027-03-31.

**Signals: 18 in total**
- **Breaches with no plan or approval:**
  - L-13 commercial past-due loans: 5.9 % against a maximum of 5.
  - L-12 housing past-due loans: 4.6 % against 4.
  - L-01 consumer past-due loans: 6.4 % against 6.
- **Late exposure reports** (the deadline was 2026-11-10):
  - L-43 from Operaciones, 11 days late.
  - L-02 from Tesorería, 8 days late.
  - L-42 from Tesorería, 6 days late.
- **Other signals:**
  - 3 limits without an owner.
  - 3 limit reviews overdue.
  - 3 high or critical risks without a limit.
  - 1 declaration out of date.
  - 1 model validation overdue.
  - 1 model validation that is not independent.
- **Breached but covered:** L-03 has a plan due 2027-01-31, and L-04, L-06 and L-07 have approvals.

What to do about each breach is for the committee and the board.

**Open items**
- `50-modelos/politica-de-riesgo-de-modelo.pdf` would belong in `00-marco/`. I didn't move anything.
- I did not offer the daily scheduled task, because nobody could confirm it. You can run `/criterio-risk-appetite:appetite-wake` by hand.
- I asked no questions in this run.

The full report is at `estado-riesgos/901777333-banco-andino-sintetico/apetito/2026-10/reporte-limit-check.md`. The run record is `corridas/salida-appetite-setup.md` in the same state folder.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that's how others who need it find it.