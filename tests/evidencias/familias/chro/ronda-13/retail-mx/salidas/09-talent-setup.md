# /criterio-talent:talent-setup talento/tba110315k21-tiendas-del-bajio-sinteticas

Cándido quedó instalado sobre Tiendas del Bajío Sintéticas (TBA110315K21), con la primera ficha del periodo 2026-11 y el reporte de vacantes. Nadie respondió preguntas, así que tomé las respuestas de los documentos.

**Configuración** (`.criterio/seleccion/TBA110315K21/config.json`):
- **Plazos y canales:** la vacante se cubre en 30 días, los datos de un candidato se conservan 120 días y cada vacante se publica en al menos 2 canales.
- **Estándar:** O*NET, con importancia exigible desde 3,5.
- **Rostrum:** no se publica.
- **Sin días de respuesta:** el procedimiento no dice en cuántos días se le responde a un candidato, así que no puse ese dato.
- **Sin marca de carpeta:** no dejé `_CRITERIO_TALENTO.txt` en la carpeta.
- **Términos:** los de la versión 1.6 quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.8.0-2026-11-16.md` y en el `.pdf` de la misma carpeta.

**Primera ficha:**
- **Candidatos:** entraron 10 candidatos de 3 vacantes. El motor calculó 18 señales.
- **CAN-204 sin autorización:** no tiene autorización de tratamiento de datos registrada, así que no llevé su hoja de vida ni sus soportes a la ficha. El motor lo avisa como "no está en la ficha" y dejé la pregunta registrada en la ficha.
- **Fotografías:** las dos `foto.jpg` no se abrieron. Solo quedó anotado su tipo y dónde están.

**Vacantes vencidas** (reporte en `estado-talento/tba110315k21-tiendas-del-bajio-sinteticas/seleccion/2026-11/reporte-vacancy-status.md`):
- **VAC-11 (PT-01):** abierta desde el 2026-09-15, plazo vencido el 2026-10-15.
- **VAC-14 (PT-04):** abierta desde el 2026-10-01, plazo vencido el 2026-10-31.
- **VAC-12:** vence el 2026-11-24.

**Reloj:** quedó sin reloj. Crear una tarea programada pide un sí explícito y nadie lo dio. Se corre a mano con `/criterio-talent:talent-wake`.

La corrida quedó registrada en `estado-talento/tba110315k21-tiendas-del-bajio-sinteticas/corridas/salida-talent-setup.md`. Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.