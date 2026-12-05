# /criterio-assistant:ea-setup direccion/presidencia

El setup de la oficina de Presidencia (Banco Andino) quedó hecho, la corrida quedó registrada y el motor encontró 12 señales. Las 8 de cruces de agenda y las 2 de sesiones están en el reporte de la semana. Las 2 de gastos, que son de la política de viajes, no las revisé en esta corrida.

Nadie contestó preguntas, así que tomé las respuestas de los documentos de `00-referencia/`:
- **Datos de la oficina:** el ejecutivo es Presidencia y la asiste Laura Gómez. La entidad es Banco Andino, país CO. La zona horaria es America/Bogota y el correo de la oficina es presidencia@bancoandino.test.
- **Órganos:** junta-directiva (nueve miembros, último jueves de cada mes) y comite-de-presidencia (los vicepresidentes, lunes).
- **Configuración:** quedó en `.criterio/direccion/presidencia/config.json` y el motor la validó sin problemas. Usé los umbrales por omisión. Los topes de viajes salen de la política: Alojamiento 200 y Alimentación 60.
- **Términos:** José Francisco Ñáñez aceptó los términos v1.6 (fecha 2026-10-26). Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca:** no dejé `_CRITERIO_DIRECCION.txt`, porque nadie la autorizó.
- **Reloj:** quedó sin reloj, porque no hubo un sí explícito. Se corre a mano con `/criterio-assistant:ea-wake`.

**Lo que muestra la agenda al 2026-10-26** (el reporte completo está en `estado-direccion/presidencia/reporte-ea-agenda.md`):
- **Cruces:** hay 8 cruces de agenda entre el 27 de octubre y el 6 de noviembre. Los dos que tocan una sesión de la junta o un vuelo son estos:
  - El 29 de octubre, «Sesión de la junta» (14:00–17:00) se cruza con «Visita del supervisor» (15:30–16:30).
  - El 5 de noviembre, «Vuelo AV 9342 Quito–Bogotá» (18:00–19:35) se cruza con «Cena de la junta del gremio» (18:30–20:00).
- **Sin acta:** al comité de presidencia del 2026-09-21 le faltan 35 días y su acta firmada no está en `40-acta/`.
- **Sin material:** a la junta del 2026-10-29 le faltan 3 días y su material no está en `20-material/`.

**Sin ficha:** quedan 4 sesiones y 8 correos de `20-correspondencia/` sin procesar. Corre `/criterio-assistant:ea-scan` para fichar sesiones y correos. Además, `90-borradores/LEEME.txt` no lleva «BORRADOR» en el nombre.

La salida completa quedó en `estado-direccion/presidencia/corridas/salida-ea-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.