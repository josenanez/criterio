# /criterio-assistant:ea-setup direccion/presidencia

The setup is done: the config is written and valid, the terms are accepted, and the agenda report ran. The meeting and email records are not built yet, so the report only covers the calendar and the folder.

**What I configured**
- **Folder:** `direccion/presidencia`, the only candidate. It has `00-referencia/`, `10-agenda/`, `20-correspondencia/`, `30-viajes/` and `90-borradores/`.
- **Entity and office:** Banco Andino (CO). The assistant is Laura Gómez and the office email is `presidencia@bancoandino.test`. These come from `oficina.md`.
- **Time zone:** `America/Bogota`.
- **Bodies:** `junta-directiva` and `comite-de-presidencia`.
- **Thresholds:** the defaults from `config.example.json`.
- **Travel limits:** Alojamiento 200 and Alimentación 60, from the travel policy.
- **Rostrum:** not published.
- **State folder:** `estado-direccion/presidencia`.
- **Report language:** `en`.

**What the inventory found**
- **Calendar:** one export, `10-agenda/agenda-2026-10-25.ics`.
- **Meetings:** 5 in total, 3 for comite-de-presidencia and 2 for junta-directiva.
- **Emails:** 9 in `20-correspondencia/`.

**Terms**
Version 1.6 is accepted by José Francisco Ñáñez, dated 2026-10-26. The summary shown is the engine's `en_corto`, which is in Spanish:

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien.

The legal notice is at https://www.josenanez.com/agents/criterio-pmo/legal#v1.9.0. The receipts are in `.criterio/terminos/` as `aceptacion-criterio-assistant-1.9.0-2026-10-26.md` and `.pdf`.

**What the agenda report found**
The report is in `estado-direccion/presidencia/reporte-ea-agenda.md`. It lists 10 signals:
- **Overlaps:** 8 calendar overlaps. Two examples are 2026-10-29, «Sesión de la junta» with «Visita del supervisor», and 2026-10-27, «Vuelo AV 9217» with «Llamada con la calificadora».
- **Minutes:** comite-de-presidencia of 2026-09-21 has no signed minutes in `40-acta/`, 35 days after the meeting.
- **Material:** junta-directiva of 2026-10-29 has no material in `20-material/`, and the meeting is 3 days away.

**What is not done**
- **Records:** 4 meetings and 8 emails have no record yet. I did not build them, so the report lists them as "run ea-scan".
- **Root mark:** I did not leave `_CRITERIO_DIRECCION.txt` in the folder, because nobody authorized it.
- **Clock:** I did not create the scheduled task, because there was no explicit yes. To run it by hand, use `/criterio-assistant:ea-wake`.
- **Draft file:** `90-borradores/LEEME.txt` has no «BORRADOR» in its name, and the report flags it.

The run is recorded as `2026-10-26-ea-setup-1`, with the output in `estado-direccion/presidencia/corridas/salida-ea-setup.md`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio.