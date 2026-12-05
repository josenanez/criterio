# /criterio-talent:talent-setup talento/900888321-clinica-altos-del-valle-sintetica

Cándido quedó instalado sobre Clínica Altos del Valle Sintética (900888321), con la configuración válida y los términos registrados. Las hojas de vida todavía no están en la ficha del periodo, porque eso lo hace `/criterio-talent:talent-scan` y no lo corrí. Nadie respondió preguntas, así que todas las respuestas salieron de los documentos.

- **Carpeta:** había una sola candidata, `talento/900888321-clinica-altos-del-valle-sintetica`, y la tomé. Tiene 60 documentos. Las dos fotos (`CAN-902` y `CAN-906`) no se procesan, porque la política no admite fotografías.
- **Configuración:** quedó en `.criterio/seleccion/900888321/config.json`.
  - Plazo de cobertura: 30 días.
  - Conservación de datos: 180 días.
  - Canales mínimos: 2.
  - Estándar de ocupaciones: CUOC.
  - Publicar en Rostrum: no.
  - Periodo: 2026-11.
- **Días para responder al candidato:** no los puse. El procedimiento de selección no los fija, y sin ellos no se comparan.
- **Términos (versión 1.6):** quedaron registrados a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes, en Markdown y PDF, están en `.criterio/terminos/aceptacion-criterio-talent-1.7.0-2026-11-16.md` y `.pdf`.
- **Marca de la carpeta:** no dejé `_CRITERIO_TALENTO.txt`, porque nadie la autorizó.
- **Reloj:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie podía darlo. Se corre a mano con `/criterio-talent:talent-wake`.

**Primera ficha:** convertí 37 de los 39 documentos de candidatos y el motor calculó el periodo. Salieron 4 señales: 2 vacantes pasadas de plazo, 1 título sin verificar y 1 referencia que contradice la hoja de vida. Esas 4 salen de los registros, no de las fichas, y por eso no hay evidencia por requisito de ningún candidato.

**Reporte de vacantes** (`vacancy-status`, en `estado-talento/…/seleccion/2026-11/reporte-vacancy-status.md`):
- **VAC-91 (PS-01):** abierta desde el 2026-08-01; su plazo de 30 días venció el 2026-08-31. Va 77 días pasada de plazo; responsable, Marcela Ospina.
- **VAC-94 (PS-07):** abierta desde el 2026-07-01; su plazo de 90 días venció el 2026-09-29. Va 48 días pasada de plazo; responsable, Julián Restrepo.
- **VAC-92 (PS-04):** su plazo vence el 2026-11-24.
- **VAC-93 (PS-03):** ya está cerrada.

Lo que mostré quedó en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-talent-setup.md`, y la corrida está registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.