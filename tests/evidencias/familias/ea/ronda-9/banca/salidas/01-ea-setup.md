# /criterio-assistant:ea-setup direccion/presidencia

Ofelia quedó lista para la oficina de Presidencia de Banco Andino (CO), y la corrida de `ea-setup` quedó registrada.

- **Configuración:** está en `.criterio/direccion/presidencia/config.json` y el estado en `estado-direccion/presidencia`. La asistente es Laura Gómez y el correo de la oficina es presidencia@bancoandino.test. Los órganos son junta-directiva y comite-de-presidencia. Los umbrales son los de `config.example.json`. Los topes de viaje son Alojamiento 200 y Alimentación 60, tomados de la política de viajes. No publica en Rostrum y el reporte sale en español. En la prueba nadie respondió preguntas, así que tomé cada respuesta de los documentos.
- **Términos:** la versión 1.6 quedó aceptada por José Francisco Ñáñez, con fecha 2026-10-26. Los comprobantes en Markdown y PDF están en `.criterio/terminos/` (`aceptacion-criterio-assistant-1.9.0-2026-10-26.md` y `.pdf`).
- **Marca de carpeta:** no dejé `_CRITERIO_DIRECCION.txt`, porque nadie la autorizó.
- **Reloj:** no creé la tarea programada porque no había quién la confirmara. Para correrlo a mano: `/criterio-assistant:ea-wake`.

El reporte `ea-agenda` sale al 2026-10-26 y está completo en `estado-direccion/presidencia/reporte-ea-agenda.md`. Esto es lo que encontró:

- **Cruces de agenda:** hay 8 en la agenda exportada el 2026-10-25. Uno es el 2026-10-29: «Sesión de la junta» (14:00–17:00) con «Visita del supervisor» (15:30–16:30). Otro es el 2026-11-05: «Vuelo AV 9342 Quito–Bogotá» (18:00–19:35) con «Cena de la junta del gremio» (18:30–20:00).
- **Acta faltante:** del comite-de-presidencia del 2026-09-21 pasaron 35 días y su acta firmada no está en `40-acta/`.
- **Material faltante:** para la junta-directiva del 2026-10-29 faltan 3 días y su material no está en `20-material/`.
- **Sin procesar:** 4 sesiones y 8 correos no tienen ficha todavía, y hay que correr `ea-scan` para procesarlos. `90-borradores/LEEME.txt` no lleva «BORRADOR» en el nombre.

El reporte no calcula nada sobre compromisos vencidos ni sobre gastos, porque eso depende de `ea-scan`.