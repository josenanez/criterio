# /criterio-assistant:ea-setup direccion/presidencia

I set up Ofelia for the Banco Andino presidency office and ran the first agenda report. The first run found 12 signals.

**What I set up**
- **Folder:** `direccion/presidencia`, the only candidate and not yet marked. I didn't leave a `_CRITERIO_DIRECCION.txt` marker, because nobody authorized writing into the documents.
- **Configuration:** `.criterio/direccion/presidencia/config.json`. I took every answer from the documents (`oficina.md`, `organos.csv`, the travel policy and `config.example.json`), and the report language is English.
- **Terms:** version 1.6, accepted for this test by José Francisco Ñáñez on 2026-10-26. The receipt is in `.criterio/terminos/` as Markdown and PDF.
- **State:** `estado-direccion/presidencia`, outside the documents folder.

**What the first run found** (cut-off 2026-10-26)
- **Calendar overlaps (8):** the calendar overlaps include the board session on 2026-10-29 (14:00–17:00) with the supervisor's visit (15:30–16:30). Two flights also overlap other events, on 2026-10-27 and 2026-11-05.
- **Missing minutes:** the comite-de-presidencia session of 2026-09-21 has no signed minutes after 35 days.
- **Missing material:** the junta-directiva session of 2026-10-29 is 3 days away and has no material in `20-material/`.
- **Expenses:** one expense is over the policy cap and one has no receipt. The agenda report doesn't list them. The Expenses report would.

**Not processed yet**
- 4 sessions and 8 emails have no record. Running `ea-scan` would create them.
- `90-borradores/LEEME.txt` has no «BORRADOR» in its name.

**No daily clock.** I didn't schedule the 7:00 weekday task, because nobody could confirm it. `/criterio-assistant:ea-wake` runs it by hand.

**Files are in `estado-direccion/presidencia/`:**
- `reporte-ea-agenda.md`
- `corridas/salida-ea-setup.md`

The run is registered as `2026-10-26-ea-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that's how others who need it find it.