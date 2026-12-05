# /criterio-treasury:collections-check 

Periodo tomado de la fecha de la prueba (2026-10-06): el último cerrado, 2026-09.

# Recaudo y cartera · Cooperativa Sierra Alta · periodo 2026-09

**Entidad:** Cooperativa Sierra Alta (1790012345001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `collections-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un pago está aplicado por más de lo que vale (`payment_double_applied`) | el pago R-01 por 1,200.00 está aplicado por 2,400.00 | 1,200.00 | — | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` fila 2 · `2026-09/60-tesoreria/recaudo/aplicacion.csv` fila 2 · `2026-09/60-tesoreria/recaudo/aplicacion.csv` fila 6 |
| 2 | Una factura vencida pasó los días de mora de la política sin gestión de cobro (`overdue_without_action`) | la factura F-24 de 23003 lleva 61 días vencida por 300.00 y no tiene gestión de cobro registrada | 300.00 | — | 61 | `2026-09/60-tesoreria/recaudo/cartera.csv` fila 5 · `00-referencia/politica-tesoreria.csv` fila 8 |

## El resultado

**Recaudo:** 4 pagos por 3,050.00 · aplicado 4,250.00 · sin aplicar 0 · aplicados de más 1 · a otro tercero 0

**Cartera:** 4 documentos de 3 clientes por 2,150.00

| Al día | 1–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|
| 400.00 | 850.00 | 600.00 | 300.00 | 0.00 |

**Gestión de cobranza:** 2 gestiones · fuera de horario 0 · semanas sobre el límite 0 · promesas incumplidas 0

## Lo que no se pudo procesar

- `2026-09/20-bancos/pacifico-2302`: no está el extracto

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/60-tesoreria/recaudo/aplicacion.csv`
- `2026-09/60-tesoreria/recaudo/cartera.csv`
- `2026-09/60-tesoreria/recaudo/recaudos.csv`

---
Corrida registrada como `2026-10-06-collections-check-1`. La salida completa quedó en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-collections-check.md`.

Los términos (versión 1.6) ya estaban vigentes y aceptados con la versión 1.9.0, así que no registré una aceptación nueva a nombre de José Francisco Ñáñez.