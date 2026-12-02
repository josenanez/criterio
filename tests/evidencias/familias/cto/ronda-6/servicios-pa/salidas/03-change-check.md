# /criterio-changes:change-check 

Términos vigentes (versión 1.6, aceptados). Dos despliegues en producción no tienen cambio que los autorice. La tabla de cambios contra su aprobación salió vacía aunque hay una exportación de cambios y cuatro actas en `10-cambios/`; no la completé por mi cuenta.

# Cada cambio con su aprobación · Servicios Profesionales del Canal Sintético · periodo 2026-11

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Despliegue sin cambio registrado (`deployment_without_change`) | D-510 · Motor de reglas: desplegado en producción el 2026-10-14 sin un cambio que lo autorice | `10-cambios/despliegues_2026-10.xlsx` fila 5 |
| 2 | Despliegue sin cambio registrado (`deployment_without_change`) | D-520 · Servicio de notificaciones: desplegado en producción el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | `10-cambios/despliegues_2026-10.xlsx` fila 6 |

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

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-change-check-1`. El reporte está en `estado-tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sinteticos/cambios/2026-11/reporte-change-check.md`.