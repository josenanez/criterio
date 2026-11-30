# /criterio-changes:change-check 

Los términos estaban vigentes, así que no hizo falta registrar una aceptación nueva. El periodo con cambios, actas y ficha es 2026-10, y el reporte siguiente es el de ese periodo. La decisión sobre cada cambio es del comité de cambios y del área de tecnología.

Mi primera corrida usó el periodo 2026-11 por error. Ese reporte no tenía ninguna aprobación, porque las actas son de octubre. Quedó un archivo sobrante en `cambios/2026-11/` y no lo borré. La corrida registrada es la de 2026-10.

# Cada cambio con su aprobación · Telecomunicaciones del Pacífico Sintéticas · periodo 2026-10

**Entidad:** TPS150310AB7 · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.5.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Cambio normal implementado antes de su aprobación | CHG-220 · Regla del cortafuegos de la red interna: implementado el 2026-10-16; el comité lo aprobó el 2026-10-22 | 6 | `cambios_2026-10.xlsx` fila 8 |
| 2 | Cambio normal sin aprobación | CHG-210 · Migración del servidor de archivos: implementado el 2026-10-06, sin aprobación en las actas | — | fila 7 |
| 3 | Despliegue sin cambio | D-510 · Motor de reglas: desplegado el 2026-10-14 sin un cambio que lo autorice | — | `despliegues_2026-10.xlsx` fila 5 |
| 4 | Despliegue sin cambio | D-520 · Servicio de notificaciones: desplegado el 2026-10-23 con CHG-999, que no está en la exportación de cambios | — | fila 6 |
| 5 | Emergencia sin revisión | CHG-310 · Reinicio del clúster de base de datos: implementado el 2026-10-03; la política da 5 días y no hay revisión en las actas | 48 | `cambios_2026-10.xlsx` fila 9 |
| 6 | Emergencia revisada tarde | CHG-320 · Parche del servidor de aplicaciones: implementado el 2026-10-09; la política da 5 días y se revisó el 2026-10-22 | 42 | fila 10 |
| 7 | Revertido sin revisión | CHG-410 · Sistema de nómina: «Revertido» el 2026-10-07, sin revisión posterior | — | fila 11 |
| 8 | Fallido sin revisión | CHG-420 · Aplicación móvil: «Fallido» el 2026-10-13, sin revisión posterior | — | fila 12 |

## El resultado

Días de la política para revisar un cambio de emergencia: 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|
| CHG-100 | Normal | 2026-10-05 | Exitoso | 2026-10-01 | — |
| CHG-101 | Estándar | 2026-10-20 | Exitoso | — | — |
| CHG-102 | Emergencia | 2026-10-10 | Exitoso | — | 2026-10-15 |
| CHG-103 | Normal | 2026-10-08 | Exitoso | 2026-10-08 | — |
| CHG-104 | Normal | 2026-10-12 | Revertido | 2026-10-08 | 2026-10-15 |
| CHG-210 | Normal | 2026-10-06 | Exitoso | — | — |
| CHG-220 | Normal | 2026-10-16 | Exitoso | 2026-10-22 | — |
| CHG-310 | Emergencia | 2026-10-03 | Exitoso | — | — |
| CHG-320 | Emergencia | 2026-10-09 | Exitoso | — | 2026-10-22 |
| CHG-410 | Normal | 2026-10-07 | Revertido | 2026-10-01 | — |
| CHG-420 | Normal | 2026-10-13 | Fallido | 2026-10-08 | — |

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de reglas | — | no |
| D-520 | 2026-10-23 | Servicio de notificaciones | CHG-999 | no |

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna. **Fuentes:** `10-cambios/cambios_2026-10.xlsx`, `10-cambios/despliegues_2026-10.xlsx`, F-01.

La salida quedó en `corridas/salida-change-check.md` y la corrida se registró como `2026-11-25-change-check-1`. El motor la registró con 12 hallazgos, y esta tabla tiene 8 filas.