# /criterio-risk-appetite:framework-check 

Términos vigentes (versión 1.6, aceptados con la versión 1.7.1). El reporte trae un límite con la revisión vencida y no trae declaración de apetito en la ficha del periodo.

# El marco y la declaración · Banco de Honduras (sintetizado) · periodo 2026-10

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-53 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

## El resultado

**Declaración de apetito:** — · revisada por la junta el — · próxima revisión —.

| Límite | Métrica | Dueño | Próxima revisión |
|---|---|---|---|
| LIM-51 | Pérdida por fraude digital trimestral | Gerencia Digital | 2027-05-20 |
| LIM-52 | Pérdida por fallas de sistemas trimestral | VP Operaciones | 2027-05-20 |
| LIM-53 | Pérdida operativa en tesorería trimestral | Gerencia Tesorería | 2026-04-10 |

Quién es el dueño de un límite y cuándo se revisa lo fija el marco: aquí se dice cuál falta o se venció.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-51 · Pérdida por fraude digital trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-52 · Pérdida por fallas de sistemas trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-53 · Pérdida operativa en tesorería trimestral: ningún área reportó su exposición de 2026-10

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
Corrida registrada como `2026-10-15-framework-check-1`. Dos aclaraciones:

- **Aceptación de términos:** no hubo que registrarla. El motor ya los tenía vigentes y no pidió aceptar, así que no se registró la aceptación a nombre de José Francisco Ñáñez.
- **Declaración de apetito:** la ficha del periodo no tiene ninguna, por lo que el reporte la deja en "—". No se puede decir si la junta la revisó a tiempo.