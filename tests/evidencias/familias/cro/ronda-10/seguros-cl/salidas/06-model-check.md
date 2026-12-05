# /criterio-risk-appetite:model-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, con comprobante del 2026-11-25. No hubo que registrar la aceptación otra vez.

Los plazos de validación por riesgo (`models.validation_months`) no están en la configuración ni en los documentos del marco. No los supuse. Por eso el reporte no compara las fechas de validación, y la columna "Vence" sale vacía. La organización tiene que fijar esos plazos para que el motor revise si hay validaciones vencidas.

## El inventario de modelos · Aseguradora de los Andes Sintética · 2026-11
Fecha de corte 2026-11-25.

**Lo que hay que atender**

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Un modelo lo validó quien lo desarrolló (`model_validation_not_independent`) | Detección de fraude transaccional: lo validó Analítica, que también lo desarrolló | Prevención del fraude | `50-modelos/inventario.csv` fila 3 |
| 2 | Un modelo en producción no tiene dueño (`model_without_owner`) | Asistente de servicio al cliente: está en producción y no tiene dueño en el inventario | — | `50-modelos/inventario.csv` fila 4 |

**El resultado**

| Modelo | Tipo | Riesgo | Dueño | En producción | Última validación | Validador |
|---|---|---|---|---|---|---|
| Scoring de originación | crédito | alto | Riesgo de crédito | sí | 2026-03-10 | Validación independiente |
| Detección de fraude transaccional | fraude | alto | Prevención del fraude | sí | 2026-05-20 | Analítica |
| Asistente de servicio al cliente | IA generativa | medio | — | sí | 2025-08-15 | Riesgo de modelo |
| Piloto de cobranza conversacional | IA generativa | bajo | Cobranza | no | — | — |

El riesgo de cada modelo y su validación son de la organización. El código solo compara fechas y nombres.

**Lo que no se pudo procesar**
- Sin `models.validation_months` en la configuración, las validaciones no se comparan.
- Ningún área reportó la exposición de 2026-11 de 11 límites: L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-22, L-32 y L-42. Esto no cambia el inventario de modelos, pero el reporte lo trae.

Ninguna pregunta fue necesaria. Fuente: `50-modelos/inventario.csv`.

La salida quedó en `estado-riesgos/96845678-0-aseguradora-de-los-andes-sintetica/corridas/salida-model-check.md`. La corrida quedó registrada como `2026-11-25-model-check-1`.