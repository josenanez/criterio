# /criterio-audit-plan:universe-check 

Los términos vigentes ya estaban aceptados (José Francisco Ñáñez, 2026-11-24), así que no volví a registrarlos. Un riesgo de la matriz apunta a una unidad que el universo auditable no tiene.

# El universo auditable · Seguros Cordillera del Sur Sintéticos · periodo 2026-11

**Entidad:** Seguros Cordillera del Sur Sintéticos (96834567-2) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Prudencia, versión 1.7.0 · **Comando:** `universe-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo de la matriz está en una unidad que el universo auditable no tiene (`risk_unit_not_in_universe`) | R-07 · Interrupción de la continuidad del negocio: la matriz lo asigna a la unidad «U-11», que no está en el universo auditable | — | — | — | `10-plan/matriz_de_riesgos.xlsx` fila 8 |

## El resultado

**Unidades en el universo auditable:** 7 · **Riesgos en la matriz:** 7

| Riesgo | Descripción | Unidad que no está en el universo |
|---|---|---|
| R-07 | Interrupción de la continuidad del negocio | U-11 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-plan/matriz_de_riesgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La salida está en `estado-auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos/corridas/salida-universe-check.md`. La corrida quedó registrada como `2026-11-24-universe-check-1`.