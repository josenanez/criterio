# /criterio-risk-appetite:appetite-scan 

Los 13 documentos llegan como nuevos frente a la corrida anterior. La ficha ya tenía todo lo que dicen la declaración y las actas, así que no hubo que corregir nada. La aprobación de LIM-51 no se registra porque el acta dice expresamente que todavía no la tiene.
Hay que revisar algo en la señal 3: la fecha de reporte de Operaciones es posterior a la fecha de corte de esta corrida. Conviene confirmarla con el área.

# Qué cambió en el apetito · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-51 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 3,700,000 HNL y el límite máximo es 3,000,000; no hay plan de acción ni aprobación del exceso | 700,000.00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-52 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (2,300,000 frente a un límite máximo de 2,000,000) y PA-52 venció el 2026-10-10 sin cerrarse | 300,000.00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-52 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-53 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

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