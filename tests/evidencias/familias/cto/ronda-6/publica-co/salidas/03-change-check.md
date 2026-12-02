# /criterio-changes:change-check 

Los términos están vigentes (versión 1.6). El reporte de noviembre de 2026 señala dos despliegues en producción sin un cambio que los autorice. La tabla de cambios del reporte salió vacía, así que ningún cambio se cruzó contra su aprobación ni su revisión. Esto no confirma que no haya cambios sin aprobar. Solo se pudo cruzar con las actas lo que la exportación de cambios trajo. La decisión sobre los despliegues es del comité de cambios.

**Despliegues sin cambio registrado**
- **D-510 (Motor de reglas):** se desplegó el 2026-10-14 sin ningún cambio que lo autorice (`10-cambios/despliegues_2026-10.xlsx`, fila 5).
- **D-520 (Servicio de notificaciones):** se desplegó el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios (fila 6).

Los despliegues D-100 y D-101 sí tienen su cambio en la exportación (CHG-100 y CHG-103).

Todo lo que llegó se procesó, y la corrida no hizo preguntas.

La salida quedó guardada en `estado-tecnologia/899999561-agencia-distrital-de-tramites-sintetica/corridas/salida-change-check.md`. La corrida quedó registrada con el id `2026-11-25-change-check-1`.

El reporte lo pasé tal cual lo escribió el motor. Usé `--today 2026-11-25` en cada llamada que lo acepta. No hizo falta registrar la aceptación de los términos a nombre de José Francisco Ñáñez, porque ya constaba aceptada en la versión 0.7.0.