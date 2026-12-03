# /criterio-risk-appetite:appetite-wake 

Hoy tocaba `appetite-scan`, porque se cumplía la revisión semanal; no había peticiones abiertas. No llegó ningún documento nuevo y la ficha de 2026-09 ya coincidía con la declaración y las actas, así que no la cambié. En el acta consta que el exceso de LIM-11 no está aprobado, y por eso no aparece como aprobación.

# Qué cambió en el apetito · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.8.0 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-11 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 148,000,000 ARS y el límite máximo es 120,000,000; no hay plan de acción ni aprobación del exceso | 28.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-12 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (92,000,000 frente a un límite máximo de 80,000,000) y PA-12 venció el 2026-10-10 sin cerrarse | 12.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-12 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-13 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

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

Quedaron registradas las dos corridas, `2026-10-15-appetite-scan-2` y `2026-10-15-appetite-wake-1`.

**Una inconsistencia en los datos:** la señal 3 dice que Operaciones reportó el 2026-10-16, que es un día después de la fecha de corte (2026-10-15). Esa fecha sale de la fila 6 de `10-exposicion/exposicion_2026-09-30.xlsx`. Hay que revisar si en el archivo está mal escrita.