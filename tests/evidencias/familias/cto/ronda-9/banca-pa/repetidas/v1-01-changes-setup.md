# /criterio-changes:changes-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Fausto quedó configurado para Banco del Istmo Sintético (155612345-2-2019, PA, USD). La primera revisión del periodo 2026-10 dejó **8 señales para atender en el reporte `change-check`**.

El cálculo completo dio 12 señales (2 por cada tipo, incluidos los incidentes y los niveles de servicio). Esas cuatro señales de incidentes y servicio no salen en este reporte. Las revisan `incident-check` y `service-check`, que no corrí.

Sin interfaz, tomé las respuestas sugeridas a partir de los documentos:
- **Plazos de la política:** 5 días para revisar un cambio de emergencia y 10 para registrar el problema de un incidente mayor.
- **Rostrum:** sí.
- **Estado:** `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico`.
- **Marca de carpeta:** no dejé `_CRITERIO_TECNOLOGIA.txt`, porque nadie la autorizó.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6 (2026-11-25). Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-changes-0.9.0-2026-11-25.md` y `.pdf`.
- **Reloj:** no hay tarea programada. Se corre a mano con `/criterio-changes:changes-wake`.

Del primer reporte (`change-check`):
- **Cambios sin aprobación a tiempo (2):**
  - CHG-220 se implementó el 2026-10-16 y el comité lo aprobó el 2026-10-22.
  - CHG-210 se implementó el 2026-10-06 y no tiene aprobación en las actas.
- **Despliegues en producción sin cambio registrado (2):**
  - D-510 (Motor de reglas).
  - D-520, que cita CHG-999, un cambio que no está en la exportación.
- **Cambios de emergencia sin revisión a tiempo (2):**
  - CHG-310 no tiene revisión en las actas.
  - CHG-320 se revisó el 2026-10-22, tarde.
- **Cambios fallidos o revertidos sin revisión (2):** CHG-410 y CHG-420.

La ficha del periodo tiene 6 aprobaciones y 3 revisiones tomadas de las actas. CHG-210 quedó fuera de las aprobaciones, porque el acta del 2026-10-01 solo lo deja pendiente de más información.

Si el comité aprueba o no un cambio lo decide el comité, no Fausto.

El reporte completo y el registro de la corrida están en:
- `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/cambios/2026-10/reporte-change-check.md`
- `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-changes-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.