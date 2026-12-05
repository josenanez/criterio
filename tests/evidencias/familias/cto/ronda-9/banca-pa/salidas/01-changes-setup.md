# /criterio-changes:changes-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Fausto quedó instalado sobre Banco del Istmo Sintético (155612345-2-2019, Panamá) para el periodo 2026-10. La corrida quedó registrada con 13 señales en total entre todos los controles.

- **Configuración:** está en `.criterio/cambios/155612345-2-2019/config.json`. Los valores salen de la política: 5 días para revisar un cambio de emergencia, 10 para el problema de un incidente mayor y 4 incidentes para abrir un problema. Rostrum quedó en sí.
- **Términos:** la versión 1.6 quedó aceptada por José Francisco Ñáñez el 2026-11-25. El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Marca de la carpeta:** no dejé `_CRITERIO_TECNOLOGIA.txt`, porque nadie la autorizó.
- **Ficha:** llevé 6 aprobaciones y 3 revisiones de las actas del comité de cambios.
- **Reloj:** quedó sin reloj, porque en una sesión sin interfaz nadie confirmó la tarea programada. Se corre a mano con `/criterio-changes:changes-wake`.

Las 8 señales del reporte `change-check` son estas:
- **Sin aprobación o aprobado tarde:**
  - CHG-210 se implementó sin aprobación en las actas.
  - CHG-220 se implementó el 2026-10-16 y se aprobó el 2026-10-22.
- **Despliegues sin cambio:**
  - D-510 no tiene cambio asociado.
  - D-520 trae CHG-999, que no está en la exportación de cambios.
- **Emergencias sin revisión a tiempo:**
  - CHG-310 no tiene revisión.
  - CHG-320 se revisó tarde.
- **Cambios revertidos o fallidos sin revisión:** CHG-410 y CHG-420.

Las otras 5 señales vienen de los controles de incidentes, problemas y niveles de servicio. Las vi en el total, pero no las detallé.

La salida del setup está en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-changes-setup.md`. El reporte completo está en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/cambios/2026-10/reporte-change-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.