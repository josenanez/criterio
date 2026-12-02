# /criterio-risk-appetite:coverage-check 

Cobertura de la matriz al 2026-11-25: R-04 y R-12, calificados Altos, no tienen límite ni indicador clave. R-06 tiene límite pero no indicador.

Los términos de la versión 1.6 ya estaban vigentes, así que no hizo falta registrar la aceptación. No hubo preguntas en esta corrida.

# Cada riesgo alto con su límite · Petrolera de los Llanos Orientales Sintética · periodo 2026-11

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.5.0 · **Comando:** `coverage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-04 · Continuidad de la operación de los campos: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tecnología | — | `00-marco/matriz_de_riesgos.xlsx` fila 5 |
| 2 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-12 · Riesgo geológico de las reservas: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Gerencia de exploración | — | `00-marco/matriz_de_riesgos.xlsx` fila 8 |

## El resultado

| Riesgo | Calificación | Con límite | Con indicador |
|---|---|---|---|
| R-01 · Riesgo de precio del crudo | Alto | sí | sí |
| R-02 · Riesgo de liquidez | Crítico | sí | sí |
| R-03 · Hurto de crudo y válvulas ilícitas en los oleoductos | Alto | sí | sí |
| R-04 · Continuidad de la operación de los campos | Alto | no | no |
| R-06 · Riesgo de contraparte | Alto | sí | no |
| R-12 · Riesgo geológico de las reservas | Alto | no | no |

Si un riesgo necesita un límite o un indicador lo decide el comité de riesgos.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-10.xlsx`: L-01 · Cuentas por cobrar vencidas de compradores de crudo: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-02 · Cobertura de caja a 90 días: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-03 · Concentración en el mayor comprador de crudo: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-04 · Pérdidas por hurto de crudo sobre ingresos: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-05 · Exposición a contrapartes sin garantía: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-06 · Pérdidas operacionales sobre el patrimonio: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-07 · Exposición al mayor contratista de perforación: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-12 · Cuentas por cobrar vencidas de gas natural: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-51 · Cartera vencida de grandes clientes: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-22 · Concentración de la producción en un campo: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-32 · Exposición en moneda extranjera: ningún área reportó su exposición de 2026-11
- `10-exposicion/exposicion_2026-10.xlsx`: L-42 · Cupos de contraparte utilizados: ningún área reportó su exposición de 2026-11

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/matriz_de_riesgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
El reporte está en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/apetito/2026-11/reporte-coverage-check.md`. La salida quedó en `corridas/salida-coverage-check.md` y la corrida se registró como `2026-11-25-coverage-check-1`, con 12 hallazgos.