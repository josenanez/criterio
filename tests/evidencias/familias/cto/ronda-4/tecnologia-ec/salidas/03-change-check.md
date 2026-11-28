# /criterio-changes:change-check 

Términos vigentes, aceptados por José Francisco Ñáñez el 2026-11-25. Corrí `change-check` para 2026-11 con fecha 2026-11-25.

**El reporte no es fiable todavía.** La ficha del periodo ya trae seis aprobaciones y tres revisiones tomadas de las actas. Aun así, la tabla de resultados del reporte muestra «Aprobado» y «Revisado» vacíos en todos los cambios. Por eso marca como sin aprobación incluso a CHG-100, que sí figura aprobado el 2026-10-01 en el acta. Revisa esa lectura antes de actuar sobre las señales. No toqué el motor ni la ficha.

# Cada cambio con su aprobación · Software del Guayas Sintético · periodo 2026-11

**Entidad:** Software del Guayas Sintético (1792468135001) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.4.0

## Lo que hay que atender (15 señales)

- **Cambios normales sin aprobación en las actas (7):** CHG-100, CHG-103, CHG-104, CHG-210, CHG-220, CHG-410 y CHG-420. Todos están en `10-cambios/cambios_2026-10.xlsx`.
- **Despliegues sin cambio que los autorice (2):**
  - D-510, Motor de reglas, desplegado el 2026-10-14 sin cambio.
  - D-520, Servicio de notificaciones, desplegado el 2026-10-23 con CHG-999, que no está en la exportación de cambios.
- **Cambios de emergencia sin revisión en el plazo de 5 días (3):**
  - CHG-310, implementado el 2026-10-03, con 48 días.
  - CHG-320, implementado el 2026-10-09, con 42 días.
  - CHG-102, implementado el 2026-10-10, con 41 días.
- **Cambios fallidos o revertidos sin revisión posterior (3):** CHG-104 (revertido), CHG-410 (revertido) y CHG-420 (fallido).

El reporte completo, con las tablas de cambios y despliegues y las citas por fila, está en `estado-tecnologia/1792468135001-software-del-guayas-sintetico/cambios/2026-10/reporte-change-check.md`.

Si un cambio se aprueba lo decide el comité de cambios; aquí solo se dice cuál llegó a producción sin su aprobación o sin su revisión.

**Registro de la corrida:** la salida quedó en `corridas/salida-change-check.md`. El motor registró la corrida como `2026-11-25-change-check-1`, con 12 hallazgos.