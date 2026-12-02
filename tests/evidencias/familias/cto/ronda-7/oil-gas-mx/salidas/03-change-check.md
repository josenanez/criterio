# /criterio-changes:change-check 

Dos despliegues en producción no tienen un cambio que los autorice. La decisión sobre ellos es del comité de cambios. La tabla de cambios del resultado salió sin filas, así que no hay aprobaciones ni revisiones que contrastar.

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar la aceptación. Pasé `--today 2026-11-25` en cada llamada.

# Cada cambio con su aprobación · Operadora de Campos del Tabasco Sintética · periodo 2026-11

**Entidad:** Operadora de Campos del Tabasco Sintética (oct160421ab5) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-510 · Motor de reglas: desplegado en producción el 2026-10-14 sin un cambio que lo autorice | `10-cambios/despliegues_2026-10.xlsx` fila 5 |
| 2 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-520 · Servicio de notificaciones: desplegado en producción el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | `10-cambios/despliegues_2026-10.xlsx` fila 6 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|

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

- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-change-check-1`. El reporte está en `estado-tecnologia/oct160421ab5-operadora-de-campos-del-tabasco-sintetica/cambios/2026-11/reporte-change-check.md`.