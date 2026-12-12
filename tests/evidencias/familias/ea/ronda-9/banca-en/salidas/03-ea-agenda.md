# /criterio-assistant:ea-agenda 

Terms are current (version 1.9.0 was already accepted), so nothing needed recording. The calendar was exported on 2026-10-25, which is within the threshold, so the engine calculated the overlaps.

# The week · Banco Andino · as of 2026-10-26 · office of Presidencia

## What needs attention

| # | Signal | What | Days | Citation |
|---|---|---|---|---|
| 1 | Meeting overlap | 2026-10-29: «Sesión de la junta» (14:00–17:00) and «Visita del supervisor» (15:30–16:30) | — | `10-agenda/agenda-2026-10-25.ics` |
| 2 | Meeting overlap | 2026-11-03: «Reunión con la firma auditora 4» (15:00–16:00) and «Visita del cliente 4» (15:30–16:30) | — | same |
| 3 | Meeting overlap | 2026-11-03: «Llamada con la casa matriz» (09:00–10:00) and «Revisión con tesorería» (09:00–09:30) | — | same |
| 4 | Meeting overlap | 2026-11-04: «Reunión con la firma auditora 1» (15:00–16:00) and «Visita del cliente 1» (15:30–16:30) | — | same |
| 5 | Meeting overlap | 2026-11-05: «Reunión con la firma auditora 2» (15:00–16:00) and «Visita del cliente 2» (15:30–16:30) | — | same |
| 6 | Meeting overlap | 2026-11-06: «Reunión con la firma auditora 3» (15:00–16:00) and «Visita del cliente 3» (15:30–16:30) | — | same |
| 7 | Meeting during a flight | «Llamada con la calificadora» (2026-10-27 19:15) falls during AV 9217 (19:00–20:00) | — | `30-viajes/MDE-itinerario-medellin.md, line 9` |
| 8 | Meeting during a flight | «Cena de la junta del gremio» (2026-11-05 18:30) falls during AV 9342 (18:00–19:35) | — | `30-viajes/UIO-itinerario-quito.md, line 9` |
| 9 | In-person meeting in Bogotá while the itinerary has the executive away | «Reunión con el sindicato» (2026-10-27 11:00); the Medellín trip is still on that day | — | `30-viajes/MDE-itinerario-medellin.md` |
| 10 | Same | «Visita a la oficina principal» (2026-10-28 14:00); the Cali trip is still on that day | — | `30-viajes/CLO-itinerario-cali.md` |
| 11 | Same | «Comité de riesgos» (2026-11-04 10:00); the Quito trip is still on that day | — | `30-viajes/UIO-itinerario-quito.md` |
| 12 | Meeting without minutes | comite-de-presidencia of 2026-09-21: 35 days passed and the signed minutes are not in 40-acta/ | 35 | `organos/comite-de-presidencia/2026-09-21/40-acta/` |
| 13 | Meeting without material | junta-directiva of 2026-10-29: 3 days left and the material is not in 20-material/ | 3 | `organos/junta-directiva/2026-10-29/20-material/` |
| 14 | Flight not in the calendar | AV 9210 Bogotá → Medellín, 2026-10-27 06:00 | — | `30-viajes/MDE-itinerario-medellin.md, line 8` |
| 15 | Flight not in the calendar | AV 9341 Bogotá → Quito, 2026-11-03 06:00 | — | `30-viajes/UIO-itinerario-quito.md, line 8` |
| 16 | Flight not in the calendar | AV 9520 Bogotá → Cali, 2026-10-28 06:30 | — | `30-viajes/CLO-itinerario-cali.md, line 8` |
| 17 | Flight not in the calendar | AV 9527 Cali → Bogotá, 2026-10-28 20:00 | — | `30-viajes/CLO-itinerario-cali.md, line 9` |

## The result

The calendar covers 2026-10-26 to 2026-11-09. The full report lists every meeting, which is 28 entries. These are the lines from it that carry data:

| Body | Meeting | Days | Material | Minutes |
|---|---|---|---|---|
| comite-de-presidencia | 2026-09-21 | -35 | 1 | no |
| comite-de-presidencia | 2026-10-05 | -21 | 3 | yes |
| comite-de-presidencia | 2026-10-19 | -7 | 1 | no |
| junta-directiva | 2026-09-24 | -32 | 2 | yes |
| junta-directiva | 2026-10-29 | 3 | no | no |

| Trip | Flight | Route | Departs | Arrives | In the calendar |
|---|---|---|---|---|---|
| Cali | AV 9520 | Bogotá → Cali | 2026-10-28 06:30 | 07:30 | no |
| Cali | AV 9527 | Cali → Bogotá | 2026-10-28 20:00 | 21:00 | no |
| Medellín | AV 9210 | Bogotá → Medellín | 2026-10-27 06:00 | 07:00 | no |
| Medellín | AV 9217 | Medellín → Bogotá | 2026-10-27 19:00 | 20:00 | yes |
| Quito | AV 9341 | Bogotá → Quito | 2026-11-03 06:00 | 07:35 | no |
| Quito | AV 9342 | Quito → Bogotá | 2026-11-05 18:00 | 19:35 | yes |

Not published in Rostrum: so says the configuration.

## What could not be processed

- `90-borradores/LEEME.txt`: a file in 90-borradores/ without «BORRADOR» in the name.

## The questions it asked

None in this run.

## Sources

`10-agenda/agenda-2026-10-25.ics`, the three itineraries in `30-viajes/` (Cali, Medellín, Quito) and the folders `organos/comite-de-presidencia/2026-09-21/40-acta/` and `organos/junta-directiva/2026-10-29/20-material/`.

The engine recorded the run as `2026-10-26-ea-agenda-1`, with 52 findings. The output file is `estado-direccion/presidencia/corridas/salida-ea-agenda.md`. It holds the full engine report, which also has the 28-entry meeting table, plus the one-line note above. The tables above are an abridged copy, so they are not identical to that file.