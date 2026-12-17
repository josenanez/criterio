# /criterio-changes:changes-scan 

Los términos están vigentes. La ficha del periodo ya traía las 7 aprobaciones y las 3 revisiones de las cuatro actas del comité de cambios, y no la modifiqué.

# Qué cambió en los cambios · Aseguradora del Río de la Plata Sintética · periodo 2026-10

**Fecha de corte:** 2026-11-25. El reporte tiene 18 señales:

- **Cambios sin aprobación o aprobados tarde (3):**
  - CHG-220 se implementó el 2026-10-16 y el comité lo aprobó el 2026-10-22, 6 días después.
  - CHG-210 y CHG-230 no tienen aprobación en las actas.
- **Despliegues en producción sin cambio (3):**
  - D-510 y D-530 no tienen ningún cambio que los autorice.
  - D-520 cita CHG-999, que no está en la exportación de cambios.
- **Cambios de emergencia sin revisión en el plazo de 5 días (3):**
  - CHG-310 y CHG-330 no tienen revisión en las actas.
  - CHG-320 se revisó el 2026-10-22, tarde.
- **Incidentes mayores sin problema con causa (3):**
  - INC-610 e INC-630 no tienen registro de problema.
  - INC-620 tiene el problema PRB-620, pero sin causa.
- **Cambios fallidos o revertidos sin revisión posterior (3):** CHG-410, CHG-420 y CHG-430.
- **Servicios por debajo del nivel del catálogo (3):**
  - S-11 Pagos en línea dio 99.4 % y el catálogo acuerda 99.9 %.
  - S-12 Aplicación móvil dio 98.7 % y el catálogo acuerda 99.5 %.
  - S-13 Portal de proveedores dio 97.9 % y el catálogo acuerda 99 %.

**Resultado:** 14 cambios en la exportación, 5 despliegues en producción, 5 incidentes mayores y 6 servicios medidos. Todo lo que llegó se procesó y no hice preguntas.

El reporte completo, con los días y las citas de cada señal, está en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica/cambios/2026-10/reporte-changes-scan.md`. Registré la corrida como `2026-11-25-changes-scan-1`, con la salida en `corridas/salida-changes-scan.md`.

Si cada cambio debió aprobarse o cada incidente tenía causa lo decide el comité de cambios y el área de tecnología.