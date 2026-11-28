# /criterio-changes:change-check 

Nota antes del reporte: las columnas «Aprobado» y «Revisado» salen vacías para todos los cambios. La ficha del periodo no tiene aprobaciones ni revisiones registradas. Se llenan con `/criterio-changes:changes-scan` sobre las actas, así que los cambios normales aparecen sin aprobación hasta que se procesen. Los términos (v1.6) están vigentes.

# Cada cambio con su aprobación · Tiendas del Rímac Sintéticas · periodo 2026-11

**Entidad:** Tiendas del Rímac Sintéticas (20609876541) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.4.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Cambio normal implementado sin aprobación (`change_without_approval`) | CHG-100 · Actualización del certificado del portal, 2026-10-05 | — | `cambios_2026-10.xlsx` fila 2 |
| 2 | ídem | CHG-103 · Ajuste del límite de sesiones, 2026-10-08 | — | fila 5 |
| 3 | ídem | CHG-104 · Nueva versión del motor de pagos, 2026-10-12 | — | fila 6 |
| 4 | ídem | CHG-210 · Migración del servidor de archivos, 2026-10-06 | — | fila 7 |
| 5 | ídem | CHG-220 · Cambio de la regla del cortafuegos de la red interna, 2026-10-16 | — | fila 8 |
| 6 | ídem | CHG-410 · Actualización del sistema de nómina, 2026-10-07 | — | fila 11 |
| 7 | ídem | CHG-420 · Nueva versión de la aplicación móvil, 2026-10-13 | — | fila 12 |
| 8 | Despliegue sin cambio (`deployment_without_change`) | D-510 · Motor de reglas, 2026-10-14, sin cambio que lo autorice | — | `despliegues_2026-10.xlsx` fila 5 |
| 9 | ídem | D-520 · Servicio de notificaciones, 2026-10-23, con CHG-999, que no está en la exportación | — | fila 6 |
| 10 | Emergencia sin revisión en plazo (`emergency_change_without_review`) | CHG-310 · Reinicio de emergencia del clúster de base de datos, 2026-10-03; la política da 5 días | 48 | `cambios_2026-10.xlsx` fila 9 |
| 11 | ídem | CHG-320 · Parche de emergencia del servidor de aplicaciones, 2026-10-09 | 42 | fila 10 |
| 12 | ídem | CHG-102 · Corrección de la conciliación de pagos, 2026-10-10 | 41 | fila 4 |
| 13 | Cambio fallido o revertido sin revisión (`failed_change_without_review`) | CHG-104 · Revertido, 2026-10-12 | — | fila 6 |
| 14 | ídem | CHG-410 · Revertido, 2026-10-07 | — | fila 11 |
| 15 | ídem | CHG-420 · Fallido, 2026-10-13 | — | fila 12 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|
| CHG-100 | Normal | 2026-10-05 | Exitoso | — | — |
| CHG-101 | Estándar | 2026-10-20 | Exitoso | — | — |
| CHG-102 | Emergencia | 2026-10-10 | Exitoso | — | — |
| CHG-103 | Normal | 2026-10-08 | Exitoso | — | — |
| CHG-104 | Normal | 2026-10-12 | Revertido | — | — |
| CHG-210 | Normal | 2026-10-06 | Exitoso | — | — |
| CHG-220 | Normal | 2026-10-16 | Exitoso | — | — |
| CHG-310 | Emergencia | 2026-10-03 | Exitoso | — | — |
| CHG-320 | Emergencia | 2026-10-09 | Exitoso | — | — |
| CHG-410 | Normal | 2026-10-07 | Revertido | — | — |
| CHG-420 | Normal | 2026-10-13 | Fallido | — | — |

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de reglas | — | no |
| D-520 | 2026-10-23 | Servicio de notificaciones | CHG-999 | no |

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-cambios/cambios_2026-10.xlsx`
- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-change-check-1`. El motor la cuenta con 12 hallazgos, mientras que la tabla muestra 15 filas. No sé a qué se debe la diferencia, porque el motor no la explica.

Por ser una prueba sin interfaz no hice ninguna pregunta. La fecha de la prueba (2026-11-25) se pasó al motor con `--today`. Los términos ya constaban como aceptados en la versión 0.4.0, así que no volví a registrar la aceptación a nombre de José Francisco Ñáñez.