# /criterio-talent:talent-setup talento/901555123-banco-cordillera-sintetico

Cándido quedó configurado para Banco Cordillera Sintético, pero la ficha de candidatos no está llevada. El motor lista 37 documentos sin ficha y pide `talent-scan`, que no corrí. Por eso el cruce de cada candidato con su perfil queda pendiente.

- **Configuración:** está en `.criterio/seleccion/901555123/config.json`. Quedó con plazo de cobertura de 45 días, conservación de datos de 180 días, 2 canales mínimos, estándar CUOC y sin publicar en Rostrum.
- **Días para responder a un candidato:** el procedimiento no los dice, así que no los puse.
- **Términos:** versión 1.6, aceptados a nombre de José Francisco Ñáñez el 2026-11-16. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca de la raíz:** no dejé `_CRITERIO_TALENTO.txt`, porque nadie podía autorizarla.
- **Documentos convertidos:** 37 de 39 documentos de `30-candidatos/`. Las dos `foto.jpg` (CAN-102 y CAN-106) no se procesan, y la política dice que no se usa la fotografía.
- **Señales del periodo 2026-11:** el motor registró 5:
  - 2 vacantes pasadas del plazo: VAC-01, vencida el 2026-09-15, y VAC-04, vencida el 2026-09-29.
  - 1 vacante con un solo canal.
  - 1 título no encontrado.
  - 1 pregunta de entrevista sobre un dato protegido.
- **Reporte `vacancy-status`:** está en `estado-talento/901555123-banco-cordillera-sintetico/seleccion/2026-11/reporte-vacancy-status.md`. Solo se detallan las 2 vacantes vencidas; las otras 3 señales no tienen detalle en esta salida.
- **Reloj:** sin tarea programada; se corre a mano con `/criterio-talent:talent-wake`.
- **Registro de la corrida:** la salida quedó en `corridas/salida-talent-setup.md` y la corrida en `2026-11-16-talent-setup-1.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.