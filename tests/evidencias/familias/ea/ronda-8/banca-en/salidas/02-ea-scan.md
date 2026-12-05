# /criterio-assistant:ea-scan 

The run is finished and registered: 52 findings, and the engine reported no record issues.

I wrote records for 5 sessions, 8 emails and 3 trips. The terms were already accepted, so I didn't show them. I made no reply draft, because no email qualified as routine. I also didn't write a record for the 2026-10-13 reply the office had already sent.

A few judgement calls, each in one line:
- The two sessions with only notes (committee 2026-09-21 and 2026-10-19) carry no agreements or commitments, because that needs a signed minutes document.
- The one `.ics` file was processed by the engine. The converter flags it as an unrecognised format, which is expected.
- The engine counts four dates in a commitment's history (original plus three moves) as three reschedules.

# Process · Banco Andino · as of 2026-10-26 · office of Presidencia

**Entity:** Banco Andino · **Cut-off date:** 2026-10-26 · **Processed:** 2026-10-26 · **Agent:** Ofelia, version 1.8.0 · **Command:** `ea-scan`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-1: «Entregar el informe 1 de seguimiento» from Diana Cruz was due on 2026-10-12 and no document supports it as done | — | Diana Cruz | 14 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 21` |
| 2 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-2: «Entregar el informe 2 de seguimiento» from Felipe Duarte was due on 2026-10-13 and no document supports it as done | — | Felipe Duarte | 13 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 22` |
| 3 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-3: «Entregar el informe 3 de seguimiento» from Laura Gómez was due on 2026-10-14 and no document supports it as done | — | Laura Gómez | 12 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 23` |
| 4 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-4: «Entregar el informe 4 de seguimiento» from Andrés Vela was due on 2026-10-15 and no document supports it as done | — | Andrés Vela | 11 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 24` |
| 5 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | junta-directiva of 2026-09-24, C-1: «Presentar el informe de cartera vencida» from Felipe Duarte was due on 2026-10-15 and no document supports it as done | — | Felipe Duarte | 11 | `organos/junta-directiva/2026-09-24/40-acta/acta-firmada.md, línea 14` |
| 6 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-5: «Entregar el informe 5 de seguimiento» from Diana Cruz was due on 2026-10-16 and no document supports it as done | — | Diana Cruz | 10 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 25` |
| 7 | A commitment is overdue and no document supports it as done (`commitment_overdue`) | comite-de-presidencia of 2026-10-05, C-6: «Entregar el informe 6 de seguimiento» from Felipe Duarte was due on 2026-10-17 and no document supports it as done | — | Felipe Duarte | 9 | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 26` |
| 8 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | oficios@supervisor.test: «Requerimiento 45: cartera reestructurada» asked for a reply by 2026-10-20 and there is no saved reply | — | — | 6 | `20-correspondencia/2026-10-08-supervisor.msg` |
| 9 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | ventas@proveedor.test: «Solicitud 1: confirmación de condiciones» asked for a reply by 2026-10-20 and there is no saved reply | — | — | 6 | `20-correspondencia/2026-10-14-solicitud-1.msg` |
| 10 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | ventas@proveedor.test: «Solicitud 2: confirmación de condiciones» asked for a reply by 2026-10-21 and there is no saved reply | — | — | 5 | `20-correspondencia/2026-10-15-solicitud-2.msg` |
| 11 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | ventas@proveedor.test: «Solicitud 3: confirmación de condiciones» asked for a reply by 2026-10-22 and there is no saved reply | — | — | 4 | `20-correspondencia/2026-10-16-solicitud-3.msg` |
| 12 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | ventas@proveedor.test: «Solicitud 4: confirmación de condiciones» asked for a reply by 2026-10-23 and there is no saved reply | — | — | 3 | `20-correspondencia/2026-10-17-solicitud-4.msg` |
| 13 | A saved email asks for a reply and its deadline passed with no saved reply (`correspondence_unanswered`) | ventas@proveedor.test: «Solicitud 5: confirmación de condiciones» asked for a reply by 2026-10-24 and there is no saved reply | — | — | 2 | `20-correspondencia/2026-10-18-solicitud-5.msg` |
| 14 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-10-29: «Sesión de la junta» (14:00–17:00) overlaps with «Visita del supervisor» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 15 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-11-03: «Reunión con la firma auditora 4» (15:00–16:00) overlaps with «Visita del cliente 4» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 16 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-11-03: «Llamada con la casa matriz» (09:00–10:00) overlaps with «Revisión con tesorería» (09:00–09:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 17 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-11-04: «Reunión con la firma auditora 1» (15:00–16:00) overlaps with «Visita del cliente 1» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 18 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-11-05: «Reunión con la firma auditora 2» (15:00–16:00) overlaps with «Visita del cliente 2» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 19 | Two of the executive's meetings overlap in the exported calendar (`meeting_conflict`) | 2026-11-06: «Reunión con la firma auditora 3» (15:00–16:00) overlaps with «Visita del cliente 3» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 20 | A meeting in the calendar falls during a flight in the executive's itinerary (`meeting_during_flight`) | «Llamada con la calificadora» (2026-10-27 19:15) falls during flight AV 9217, which departs at 19:00 and arrives at 20:00 | — | — | — | `30-viajes/MDE-itinerario-medellin.md, línea 9` · `10-agenda/agenda-2026-10-25.ics` |
| 21 | A meeting in the calendar falls during a flight in the executive's itinerary (`meeting_during_flight`) | «Cena de la junta del gremio» (2026-11-05 18:30) falls during flight AV 9342, which departs at 18:00 and arrives at 19:35 | — | — | — | `30-viajes/UIO-itinerario-quito.md, línea 9` · `10-agenda/agenda-2026-10-25.ics` |
| 22 | An in-person meeting in the executive's home city falls while the itinerary has them travelling in another city (`meeting_while_away`) | «Reunión con el sindicato» (2026-10-27 11:00) is in person in Bogotá (Sede principal, Bogotá) and that day the trip to Medellín is still on | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `30-viajes/MDE-itinerario-medellin.md` |
| 23 | An in-person meeting in the executive's home city falls while the itinerary has them travelling in another city (`meeting_while_away`) | «Visita a la oficina principal» (2026-10-28 14:00) is in person in Bogotá (Oficina principal, Bogotá) and that day the trip to Cali is still on | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `30-viajes/CLO-itinerario-cali.md` |
| 24 | An in-person meeting in the executive's home city falls while the itinerary has them travelling in another city (`meeting_while_away`) | «Comité de riesgos» (2026-11-04 10:00) is in person in Bogotá (Sala de juntas, sede principal, Bogotá) and that day the trip to Quito is still on | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `30-viajes/UIO-itinerario-quito.md` |
| 25 | A travel expense is over the policy limit (`expense_over_policy`) | G-04 · Alojamiento: 265,00 goes over the policy limit, 200,00 | 65,00 | — | — | `30-viajes/gastos.csv` row 5 |
| 26 | A travel expense has no receipt (`expense_without_receipt`) | G-05 · Alimentación: it has no receipt | 52,00 | — | — | `30-viajes/gastos.csv` row 6 |
| 27 | The configured days after a meeting have passed and its signed minutes are not there (`meeting_without_minutes`) | comite-de-presidencia of 2026-09-21: 35 days went by and its signed minutes are not in 40-acta/ | — | — | 35 | `organos/comite-de-presidencia/2026-09-21/40-acta/` |
| 28 | A pending decision has a date that sets it within the configured days (`decision_deadline`) | comite-de-presidencia, D-2: «Sede de la oficina regional» is due on 2026-11-04, in 9 days, and is still pending | — | — | 9 | `organos/comite-de-presidencia/2026-10-05/20-material/propuesta-2.md, línea 3: «La decisión vence el 2026-11-04»` |
| 29 | A pending decision has a date that sets it within the configured days (`decision_deadline`) | comite-de-presidencia, D-1: «Proveedor de la mesa de ayuda» is due on 2026-11-03, in 8 days, and is still pending | — | — | 8 | `organos/comite-de-presidencia/2026-10-05/20-material/propuesta-1.md, línea 3: «La decisión vence el 2026-11-03»` |
| 30 | A pending decision has a date that sets it within the configured days (`decision_deadline`) | junta-directiva, D-1: «Proveedor del centro de datos alterno» is due on 2026-11-02, in 7 days, and is still pending | — | — | 7 | `organos/junta-directiva/2026-09-24/20-material/propuesta-centro-de-datos.md, línea 3: «La oferta del proveedor actual vence el 2026-11-02»` |
| 31 | Within the configured days before a governing-body meeting, its materials are not in the folder (`meeting_without_material`) | junta-directiva of 2026-10-29: 3 days left and its material is not in 20-material/ | — | — | 3 | `organos/junta-directiva/2026-10-29/20-material/` |
| 32 | A commitment was moved more times than configured (`commitment_rescheduled`) | comite-de-presidencia of 2026-10-05, C-7: «Presentar el plan 7 de mejora» was moved 3 times (2026-09-30, 2026-10-20, 2026-12-04) | — | Laura Gómez | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 27` |
| 33 | A commitment was moved more times than configured (`commitment_rescheduled`) | comite-de-presidencia of 2026-10-05, C-8: «Presentar el plan 8 de mejora» was moved 3 times (2026-09-30, 2026-10-20, 2026-12-05) | — | Andrés Vela | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 28` |
| 34 | A commitment was moved more times than configured (`commitment_rescheduled`) | comite-de-presidencia of 2026-10-05, C-9: «Presentar el plan 9 de mejora» was moved 3 times (2026-09-30, 2026-10-20, 2026-12-06) | — | Diana Cruz | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 29` |
| 35 | A commitment was moved more times than configured (`commitment_rescheduled`) | junta-directiva of 2026-09-24, C-2: «Entregar el plan de continuidad del negocio» was moved 3 times (2026-10-15, 2026-10-30, 2026-11-20) | — | Andrés Vela | — | `organos/junta-directiva/2026-09-24/40-acta/acta-firmada.md, línea 15` |
| 36 | A flight in the itinerary is not in the calendar: that time looks free (`trip_not_in_agenda`) | flight AV 9210 (Bogotá → Medellín) departs on 2026-10-27 06:00 and is not in the calendar: that time shows as free | — | — | — | `30-viajes/MDE-itinerario-medellin.md, línea 8` |
| 37 | A flight in the itinerary is not in the calendar: that time looks free (`trip_not_in_agenda`) | flight AV 9341 (Bogotá → Quito) departs on 2026-11-03 06:00 and is not in the calendar: that time shows as free | — | — | — | `30-viajes/UIO-itinerario-quito.md, línea 8` |
| 38 | A flight in the itinerary is not in the calendar: that time looks free (`trip_not_in_agenda`) | flight AV 9520 (Bogotá → Cali) departs on 2026-10-28 06:30 and is not in the calendar: that time shows as free | — | — | — | `30-viajes/CLO-itinerario-cali.md, línea 8` |
| 39 | A flight in the itinerary is not in the calendar: that time looks free (`trip_not_in_agenda`) | flight AV 9527 (Cali → Bogotá) departs on 2026-10-28 20:00 and is not in the calendar: that time shows as free | — | — | — | `30-viajes/CLO-itinerario-cali.md, línea 9` |
| 40 | An agreement in the minutes has no date (`agreement_without_date`) | comite-de-presidencia of 2026-10-05, A-10: «Renovar las pólizas de la sede» has no date | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 17` |
| 41 | An agreement in the minutes has no date (`agreement_without_date`) | comite-de-presidencia of 2026-10-05, A-11: «Publicar el informe de sostenibilidad» has no date | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 18` |
| 42 | An agreement in the minutes has no date (`agreement_without_date`) | comite-de-presidencia of 2026-10-05, A-7: «Ajustar el presupuesto de mercadeo» has no date | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 14` |
| 43 | An agreement in the minutes has no date (`agreement_without_date`) | comite-de-presidencia of 2026-10-05, A-8: «Contratar la consultoría de procesos» has no date | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 15` |
| 44 | An agreement in the minutes has no date (`agreement_without_date`) | comite-de-presidencia of 2026-10-05, A-9: «Migrar el archivo documental» has no date | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 16` |
| 45 | An agreement in the minutes has no date (`agreement_without_date`) | junta-directiva of 2026-09-24, A-3: «Contratar la auditoría del sistema de pagos» has no date | — | — | — | `organos/junta-directiva/2026-09-24/40-acta/acta-firmada.md, línea 11` |
| 46 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-1: «Renovar las pólizas de la sede» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 8` |
| 47 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-2: «Publicar el informe de sostenibilidad» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 9` |
| 48 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-3: «Actualizar el manual de compras» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 10` |
| 49 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-4: «Revisar el tablero de indicadores» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 11` |
| 50 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-5: «Cerrar el proyecto de nómina» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 12` |
| 51 | An agreement in the minutes has no owner (`agreement_without_owner`) | comite-de-presidencia of 2026-10-05, A-6: «Definir el plan de capacitación» has no owner | — | — | — | `organos/comite-de-presidencia/2026-10-05/40-acta/acta-firmada.md, línea 13` |
| 52 | An agreement in the minutes has no owner (`agreement_without_owner`) | junta-directiva of 2026-09-24, A-2: «Actualizar la política de viajes» has no owner | — | — | — | `organos/junta-directiva/2026-09-24/40-acta/acta-firmada.md, línea 10` |

## The result

Not published in Rostrum: so says the configuration.

## What could not be processed

- `90-borradores/LEEME.txt`: a file in 90-borradores/ without «BORRADOR» in the name

## The questions it asked

None in this run.

## Sources

The full list of 45 cited sources is in `estado-direccion/presidencia/reporte-ea-scan.md`: the agenda export, the 7 emails with a pending reply, the 3 itineraries, `gastos.csv`, and the minutes, material and folders cited in the table.

The report is saved at `estado-direccion/presidencia/reporte-ea-scan.md`, and the run's output at `estado-direccion/presidencia/corridas/salida-ea-scan.md`.