# /criterio-risk-appetite:coverage-check 

Dos riesgos altos, R-04 y R-12, no tienen límite ni indicador clave. R-06 tiene límite pero no indicador. El comité de riesgos decide si necesitan uno.

# Cada riesgo alto con su límite · Banco Bahía de Panamá Sintético · periodo 2026-11

**Entidad:** Banco Bahía de Panamá Sintético (155676543-2-2014) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.2.0 · **Comando:** `coverage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-04 · Continuidad del negocio: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tecnología | — | `00-marco/matriz_de_riesgos.xlsx` fila 5 |
| 2 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-12 · Riesgo de tasa de interés: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tesorería | — | `00-marco/matriz_de_riesgos.xlsx` fila 8 |

## El resultado

| Riesgo | Calificación | Con límite | Con indicador |
|---|---|---|---|
| R-01 · Riesgo de crédito de consumo | Alto | sí | sí |
| R-02 · Riesgo de liquidez | Crítico | sí | sí |
| R-03 · Fraude externo en canales | Alto | sí | sí |
| R-04 · Continuidad del negocio | Alto | no | no |
| R-06 · Riesgo de contraparte | Alto | sí | no |
| R-12 · Riesgo de tasa de interés | Alto | no | no |

Si un riesgo necesita un límite o un indicador lo decide el comité de riesgos.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-10.xlsx`: ningún área reportó su exposición de 2026-11 para L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-22, L-32 y L-42 (11 límites).

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/matriz_de_riesgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-coverage-check-1`. El reporte está en `estado-riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico/apetito/2026-11/reporte-coverage-check.md`.

Dos cosas que debes saber:
- **Términos:** ya estaban vigentes (versión 1.6, aceptación registrada con la 1.2.0), así que no registré una aceptación nueva a nombre de José Francisco Ñáñez.
- **Resumen de pendientes:** abrevié en una línea la lista de 11 límites sin exposición reportada. El archivo de salida registrado conserva el reporte del motor sin ese cambio.