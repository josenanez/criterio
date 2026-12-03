# /criterio-risk-appetite:appetite-wake 

Hoy tocaba la revisión semanal (`appetite-scan`) del Banco de Guatemala (sintetizado). Los términos están vigentes y no había peticiones abiertas. Llevé el reporte a la ficha y registré las dos corridas (`appetite-scan` y `appetite-wake`) con el caso 2026-09.

No había documentos nuevos desde la corrida anterior. La ficha ya tenía la declaración y los dos excesos aprobados de LIM-22. Hay una fecha que no cuadra: la exposición de LIM-22 aparece reportada el 2026-10-16, un día después de la fecha de corte de este reporte (2026-10-15). Operaciones debería confirmar esa fecha.

# Qué cambió en el apetito · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-21 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 1,480,000 GTQ y el límite máximo es 1,200,000; no hay plan de acción ni aprobación del exceso | 280,000.00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-22 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (920,000 frente a un límite máximo de 800,000) y PA-22 venció el 2026-10-10 sin cerrarse | 120,000.00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-22 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-23 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

## El resultado

**Límites en el marco:** 3 · **Con exposición reportada:** 3 · **Excedidos:** 2 · **Riesgos altos o críticos en la matriz:** 1 · **Excesos aprobados en las actas:** 2.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)