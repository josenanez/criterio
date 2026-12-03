# /criterio-risk-appetite:appetite-wake 

Hoy tocaba `appetite-scan`, la revisión semanal. No había peticiones en Rostrum y los términos están vigentes.

No llegó ningún documento nuevo desde la corrida anterior. La ficha del periodo ya tenía la declaración y las dos aprobaciones de exceso de LIM-32, así que no hubo nada que agregarle. Quedan cuatro señales abiertas.

# Qué cambió en el apetito · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-31 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 74,000,000 CRC y el límite máximo es 60,000,000; no hay plan de acción ni aprobación del exceso | 14.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | LIM-32 · Pérdida por fallas de sistemas trimestral: la exposición de 2026-09 sigue excedida (46,000,000 frente a un límite máximo de 40,000,000) y PA-32 venció el 2026-10-10 sin cerrarse | 6.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | LIM-32 · Pérdida por fallas de sistemas trimestral: Operaciones reportó su exposición de 2026-09 el 2026-10-16, y el marco da 8 días después del cierre: hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-33 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

## El resultado

**Límites en el marco:** 3 · **Con exposición reportada:** 3 · **Excedidos:** 2 · **Riesgos altos o críticos en la matriz:** 1 · **Excesos aprobados en las actas:** 2.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal, el país y la moneda? → Banco de Costa Rica (sintetizado), 9300000003 (sintética: la exportación no la trae), CR, CRC
- ¿Cuál es el último periodo cerrado? → 2026-09 (el trimestre cerrado; los cortes son trimestrales, junio y septiembre)
- ¿Cuántos días después del cierre tienen las áreas para reportar su exposición? → 8, según la declaración (punto 3) y la normativa (Acuerdo SUGEF 2-10, art. 9), que los dicen en días hábiles; el motor los cuenta como días calendario
- ¿Cada cuántos meses revisa la junta la declaración y cada cuántos se revisa un límite? → 12 y 12, según la declaración (puntos 2 y 4)
- ¿Se publica en Rostrum? → Sí
- ¿Dónde se guarda el estado? → estado-riesgos/9300000003-banco-de-costa-rica-sintetizado
- ¿Acepta los términos? → Sí: José Francisco Ñáñez, 2026-10-15

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Las dos corridas quedaron registradas: `2026-10-15-appetite-scan-2` y `2026-10-15-appetite-wake-1`, las dos con el periodo 2026-09.

Hay un problema en los datos de prueba. En la señal 3, la exportación dice que Operaciones reportó el 2026-10-16, un día después del 2026-10-15, la fecha de corte de esta prueba. Esa fecha viene tal cual de `10-exposicion/exposicion_2026-09-30.xlsx` fila 6, así que conviene revisarla.