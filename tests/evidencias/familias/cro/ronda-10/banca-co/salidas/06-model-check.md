# /criterio-risk-appetite:model-check 

Los términos ya estaban vigentes y aceptados (versión 1.8.1), así que no registré ninguna aceptación nueva. El reporte sale de la configuración de Banco Andino Sintético (901777333), con corte al 2026-11-25. Dos modelos en producción tienen problemas con la validación, y no hay modelos sin dueño.

# El inventario de modelos · Banco Andino Sintético · periodo 2026-11

**Entidad:** Banco Andino Sintético (901777333) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.8.1 · **Comando:** `model-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un modelo en producción no se ha validado, o su última validación pasó el plazo de su riesgo (`model_validation_overdue`) | Scoring de originación (crédito, riesgo alto): la última validación es del 2025-06-30 y la política la pide cada 12 meses | — | Riesgo de crédito | 148 | `50-modelos/inventario.csv` fila 2 |
| 2 | Un modelo lo validó quien lo desarrolló (`model_validation_not_independent`) | Detección de fraude transaccional: lo validó Analítica, que también lo desarrolló | — | Prevención del fraude | — | `50-modelos/inventario.csv` fila 3 |

## El resultado

| Modelo | Tipo | Riesgo | Dueño | En producción | Última validación | Vence | Validador |
|---|---|---|---|---|---|---|---|
| Scoring de originación | crédito | alto | Riesgo de crédito | sí | 2025-06-30 | 2026-06-30 | Validación independiente |
| Detección de fraude transaccional | fraude | alto | Prevención del fraude | sí | 2026-05-20 | 2027-05-20 | Analítica |
| Asistente de servicio al cliente | IA generativa | medio | Canales digitales | sí | 2025-08-15 | 2027-08-15 | Riesgo de modelo |
| Piloto de cobranza conversacional | IA generativa | bajo | Cobranza | no | — | — | — |

El riesgo de cada modelo y su validación son de la organización: el código compara fechas y nombres.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-10.xlsx`: 15 límites (L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-13, L-22, L-23, L-32, L-33, L-42, L-43): ningún área reportó su exposición de 2026-11. Esto no afecta al inventario de modelos.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-modelos/inventario.csv`

Dejé la salida en `estado-riesgos/901777333-banco-andino-sintetico/corridas/salida-model-check.md` y registré la corrida como `2026-11-25-model-check-1`. En ese archivo la lista de los 15 límites sin reporte está completa, una línea por límite; aquí la resumí.