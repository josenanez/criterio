# /criterio-assistant:ea-setup direccion/presidencia

Ofelia is set up for the Presidencia office at Banco Andino, with the terms accepted. The first pass found 12 signals.

No one could answer questions, so I took each answer from the documents. I did not leave the `_CRITERIO_DIRECCION.txt` marker in the folder or create the daily clock, because no one confirmed either. To run the daily check by hand, use `/criterio-assistant:ea-wake`.

**What I set up**
- **Folder:** `direccion/presidencia`, the only candidate.
- **What was in it:** one calendar export (2026-10-25), 5 sessions (3 comité de presidencia, 2 junta directiva) and 9 saved emails.
- **Office:** executive Presidencia, assistant Laura Gómez, office email presidencia@bancoandino.test, time zone America/Bogota. The documents give no country, so I left it out.
- **Bodies followed:** junta-directiva and comite-de-presidencia.
- **Thresholds:** the defaults. Travel limits come from the travel policy: Alojamiento 200 and Alimentación 60.
- **Rostrum:** no publishing.
- **Report language:** English.
- **Terms v1.6:** accepted by José Francisco Ñáñez on 2026-10-26. The receipts are `.criterio/terminos/aceptacion-criterio-assistant-1.8.0-2026-10-26.md` and `.pdf`. The legal note is https://www.josenanez.com/agents/criterio-pmo/legal#v1.8.0.
- **Where things live:** the config is `.criterio/direccion/presidencia/config.json` and the state folder is `estado-direccion/presidencia`.

**What the first pass found (as of 2026-10-26)**
- **Calendar overlaps (8):**
  - 2026-10-27: the flight AV 9217 overlaps the call with the rating agency.
  - 2026-10-29: the board session (14:00–17:00) overlaps the supervisor's visit (15:30–16:30).
  - 2026-11-03: two overlaps.
  - 2026-11-04: one overlap.
  - 2026-11-05: two overlaps, one of them the flight AV 9342 and the guild board dinner.
  - 2026-11-06: one overlap.
- **Minutes missing:** the comité de presidencia of 2026-09-21 has no signed minutes in `40-acta/` after 35 days.
- **Material missing:** the junta directiva of 2026-10-29 is 3 days away and `20-material/` has no material.
- **Travel expenses:** 1 over the policy limit and 1 without a receipt.

Four sessions and eight emails have no record yet, so `ea-scan` is the next command to run. `90-borradores/LEEME.txt` also lacks "BORRADOR" in its name.

Files are in `estado-direccion/presidencia`:
- `reporte-ea-agenda.md`
- `corridas/salida-ea-setup.md` (the run record)

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.