# /criterio-changes:changes-setup tecnologia/901222444-banco-meridiano-sintetico

I'm Fausto. I put each change next to its approval and each service next to its level. I don't approve changes or rate incidents.

Setup is finished for Banco Meridiano Sintético (901222444), period 2026-10, with the report in English. Nobody was asked anything, so I took the answers from the documents and your instructions.

- **Terms:** version 1.6 is recorded for José Francisco Ñáñez, dated 2026-11-25. The receipt is in `.criterio/terminos/`, as Markdown and PDF.
- **Policy values:** 5 days to review an emergency change, 10 days to record a major incident's problem, and 4 incidents a month to open a problem. I took these from the policy PDF.
- **Assumptions:** country CO and currency COP come from the folder name, not from a document. The period, Rostrum publishing (yes) and the state folder are the suggested defaults.
- **No folder mark** was left, and **no schedule was created**. Run `/criterio-changes:changes-wake` by hand when you want it.

I processed the four committee minutes and wrote 7 approvals and 3 reviews to the record. CHG-210 was only presented and left pending, so it is not an approval.

The change-check report for 2026-10 has 12 signals:
- **No approval, or approval after the fact (3):**
  - CHG-210 and CHG-230 have no approval in the minutes.
  - CHG-220 was implemented on 2026-10-16 and approved on 2026-10-22.
- **Production deployments with no registered change (3):**
  - D-510 and D-530 name no change.
  - D-520 cites CHG-999, which is not in the change export.
- **Emergency changes with no review inside the 5-day policy window (3):**
  - CHG-310 and CHG-330 have no review in the minutes.
  - CHG-320 was reviewed on 2026-10-22, after its deadline.
- **Failed or rolled-back changes with no review (3):** CHG-410, CHG-420 and CHG-430.

The engine's other checks (major incidents without a problem, recurring incidents, services below their level) add 7 more signals, for 19 in total. Those 7 aren't in this report. Each has its own command.

The first `reporte` call crashed because I wrote the `questions` entries as plain strings. I rewrote them as question/answer pairs, recomputed, and the report then ran cleanly.

The full report is at `estado-tecnologia/901222444-banco-meridiano-sintetico/cambios/2026-10/reporte-change-check.md`. The run is registered as `2026-11-25-changes-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.