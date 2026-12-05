# /criterio-changes:changes-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Fausto quedó instalado sobre Banco del Istmo Sintético (155612345-2-2019, PA), con la primera ficha de 2026-10 y la corrida registrada.

**Respuestas que tomé de los documentos** (nadie contestó):
- **Carpeta:** `tecnologia/155612345-2-2019-banco-del-istmo-sintetico`, la única candidata.
- **Plazos de la política:** 5 días para revisar un cambio de emergencia y 10 para el problema de un incidente mayor.
- **Estado y Rostrum:** el estado va en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico` y publico en Rostrum.
- **Marca de la carpeta:** no dejé `_CRITERIO_TECNOLOGIA.txt`, porque nadie la autorizó.
- **Términos:** la versión 1.6 la aceptó José Francisco Ñáñez el 2026-11-25. El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Configuración:** `.criterio/cambios/155612345-2-2019/config.json`.

**Primera ficha:** llevé a `cambios/2026-10/ficha.json` 6 aprobaciones y 3 revisiones de las 4 actas del comité de cambios. No hubo problemas de registro.

**Lo que encontré:** el motor da 12 señales en total entre todas las revisiones. El reporte `reporte-change-check.md` muestra las 8 de cambios y despliegues:
- **Aprobación tardía:** CHG-220 se implementó el 2026-10-16 y el comité lo aprobó el 2026-10-22.
- **Sin aprobación:** CHG-210 se implementó sin aprobación en las actas.
- **Despliegues sin cambio:** D-510 no tiene cambio. D-520 cita CHG-999, que no está en la exportación.
- **Emergencias:** CHG-310 no tiene revisión. CHG-320 se revisó el 2026-10-22, fuera de los 5 días.
- **Revertido o fallido sin revisión:** CHG-410 y CHG-420 no tienen revisión posterior.

Las otras 4 señales (incidentes mayores sin problema y servicios bajo su nivel) las calcula el motor en los comandos `incident-check` y `service-check`. No las corrí aquí y no las detallo.

Si se aprueba o no un cambio lo decide el comité de cambios.

**Reloj:** quedó sin reloj, porque la tarea programada exige un sí explícito y nadie podía darlo. Se corre a mano con `/criterio-changes:changes-wake`. La salida de esta sesión está en `corridas/salida-changes-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.