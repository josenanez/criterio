# /criterio-risk-appetite:coverage-check 

Dos riesgos altos, R-04 y R-12, no tienen límite ni indicador clave. R-06 tiene límite pero no indicador. La exposición reportada es de 2026-10, por eso el motor la lista como no procesada para 2026-11.

# Cada riesgo alto con su límite · Minera del Nordeste Antioqueño Sintética · periodo 2026-11

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.5.0 · **Comando:** `coverage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-04 · Continuidad de la operación de la planta: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tecnología | — | `00-marco/matriz_de_riesgos.xlsx` fila 5 |
| 2 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-12 · Riesgo geotécnico del tajo: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Gerencia de planeación minera | — | `00-marco/matriz_de_riesgos.xlsx` fila 8 |

## El resultado

| Riesgo | Calificación | Con límite | Con indicador |
|---|---|---|---|
| R-01 · Riesgo de precio de los metales | Alto | sí | sí |
| R-02 · Riesgo de liquidez | Crítico | sí | sí |
| R-03 · Hurto de mineral y concentrado | Alto | sí | sí |
| R-04 · Continuidad de la operación de la planta | Alto | no | no |
| R-06 · Riesgo de contraparte | Alto | sí | no |
| R-12 · Riesgo geotécnico del tajo | Alto | no | no |

Si un riesgo necesita un límite o un indicador lo decide el comité de riesgos.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-10.xlsx`: ningún área reportó su exposición de 2026-11 para L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-51, L-22, L-32 y L-42 (12 límites).

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/matriz_de_riesgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
Nota: en la lista de "no se pudo procesar" resumí los 12 límites en una sola línea. El reporte completo, con una línea por límite, está en `estado-riesgos/900555476-minera-del-nordeste-antioqueno-sintetica/apetito/2026-11/reporte-coverage-check.md`. La corrida quedó registrada como `2026-11-25-coverage-check-1`.

Los términos (versión 1.6) ya estaban vigentes. El motor no pidió registrar la aceptación de José Francisco Ñáñez, así que no la registré.