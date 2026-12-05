# /criterio-sales:churn-check 

Los términos estaban vigentes (versión 1.6, ya aceptados), así que no hizo falta registrar la aceptación.

# Los clientes perdidos · Manufacturas del Bajío · periodo 2026-11

**Entidad:** Manufacturas del Bajío (MBA120315KT4) · **Fecha de corte:** 2026-11-03 · **Procesado:** 2026-11-05 · **Agente:** Augusto, versión 1.8.0 · **Comando:** `churn-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un cliente perdido sigue con oportunidades abiertas en el embudo (`churned_account_in_pipeline`) | Automotriz Norte S.A. de C.V.: se perdió el 2026-09-30 y sigue con 2 oportunidades abiertas en el embudo (OPP-1421, OPP-1428) | 2,160,000.00 | — | — | `70-clientes/clientes-perdidos.csv` fila 4 |
| 2 | Un cliente perdido no tiene motivo registrado (`churn_without_reason`) | Servicios Integrales: se perdió el 2026-09-12 y no tiene un motivo registrado | — | — | — | `70-clientes/clientes-perdidos.csv` fila 5 |

## El resultado

| Cuenta | Nombre | Se perdió | Motivo | Oportunidades abiertas |
|---|---|---|---|---|
| X-901 | Distribuidora del Norte | 2026-07-20 | Precio | — |
| X-902 | Comercial del Sur | 2026-08-11 | Cambio de proveedor | — |
| 001A0000140000AaQZ | Automotriz Norte S.A. de C.V. | 2026-09-30 | Cierre de la operación en el país | OPP-1421, OPP-1428 |
| X-903 | Servicios Integrales | 2026-09-12 | — | — |

## Lo que no se pudo procesar

- `20-comite/`: la ficha no trae el pronóstico comprometido de 2026-11: sin él no se compara

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-clientes/clientes-perdidos.csv`

La corrida quedó registrada como `2026-11-05-churn-check-1`. El texto de arriba está guardado en `estado-comercial/MBA120315KT4-manufacturas-del-bajio/corridas/salida-churn-check.md`.