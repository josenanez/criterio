# /criterio-risk-appetite:appetite-wake 

Hoy solo tocaba `appetite-scan`, por la revisión semanal. No había peticiones ni documentos nuevos. La ficha de 2026-09 ya coincidía con la declaración y con las dos actas del comité, así que no cambió.

# Qué cambió en el apetito · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-41 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 1,036,000,000 PYG y el límite máximo es 840,000,000; no hay plan de acción ni aprobación del exceso | 196.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-42 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (644,000,000 frente a un límite máximo de 560,000,000) y PA-42 venció el 2026-10-10 sin cerrarse | 84.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-42 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-43 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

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

---

Dejé registradas las dos corridas con el caso 2026-09: `2026-10-15-appetite-scan-2` y `2026-10-15-appetite-wake-1`.

La señal 3 dice que el reporte se entregó el 2026-10-16, un día después de la fecha de corte de esta prueba (2026-10-15). Así viene en `10-exposicion/exposicion_2026-09-30.xlsx` fila 6. Conviene revisar si ese dato es correcto.