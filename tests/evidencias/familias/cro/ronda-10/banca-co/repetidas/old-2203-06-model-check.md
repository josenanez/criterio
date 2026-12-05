# /criterio-risk-appetite:model-check 

Un modelo de fraude lo validó quien lo desarrolló. La configuración no trae los plazos de validación por riesgo (`models.validation_months`) y ningún documento del marco los fija, así que las fechas de validación no se comparan.

# El inventario de modelos · Banco Andino Sintético · periodo 2026-11

**Entidad:** Banco Andino Sintético (901777333) · **Fecha de corte:** 2026-11-25 · **Agente:** Severo 1.8.1 · **Comando:** `model-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Un modelo lo validó quien lo desarrolló (`model_validation_not_independent`) | Detección de fraude transaccional: lo validó Analítica, que también lo desarrolló | Prevención del fraude | `50-modelos/inventario.csv` fila 3 |

## El resultado

| Modelo | Tipo | Riesgo | Dueño | En producción | Última validación | Validador |
|---|---|---|---|---|---|---|
| Scoring de originación | crédito | alto | Riesgo de crédito | sí | 2025-06-30 | Validación independiente |
| Detección de fraude transaccional | fraude | alto | Prevención del fraude | sí | 2026-05-20 | Analítica |
| Asistente de servicio al cliente | IA generativa | medio | Canales digitales | sí | 2025-08-15 | Riesgo de modelo |
| Piloto de cobranza conversacional | IA generativa | bajo | Cobranza | no | — | — |

## Lo que no se pudo procesar

- 15 límites de `10-exposicion/exposicion_2026-10.xlsx` (L-01 a L-07, L-12, L-13, L-22, L-23, L-32, L-33, L-42 y L-43): ningún área reportó su exposición de 2026-11.
- `50-modelos/`: sin `models.validation_months` no se comparan las validaciones, así que la columna «Vence» queda vacía.

La corrida quedó registrada como `2026-11-25-model-check-1`. La salida completa está en `estado-riesgos/901777333-banco-andino-sintetico/corridas/salida-model-check.md`.