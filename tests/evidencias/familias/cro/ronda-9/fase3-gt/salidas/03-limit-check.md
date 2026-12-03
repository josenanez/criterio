# /criterio-risk-appetite:limit-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar la aceptación. El reporte es del periodo 2026-09, con fecha de corte 2026-10-15. El motor da dos límites excedidos y un reporte fuera de plazo.

# Cada exposición contra su límite · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Exposición sobre el límite, sin plan ni aprobación (`limit_breached_without_plan`) | LIM-21 · Pérdida por fraude digital trimestral: 1,480,000 GTQ frente a un máximo de 1,200,000. No hay plan de acción ni aprobación del exceso | 280,000.00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Exposición excedida con el plan vencido (`breach_plan_overdue`) | LIM-22 · Pérdida por fallas de sistemas trimestral: 920,000 frente a un máximo de 800,000. PA-22 venció el 2026-10-10 sin cerrarse | 120,000.00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Reporte fuera del plazo del marco (`exposure_report_late`) | LIM-22: Operaciones reportó el 2026-10-16. El marco da 8 días después del cierre, hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-21 | Pérdida por fraude digital trimestral | máximo 1,200,000 GTQ | 1,480,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-22 | Pérdida por fallas de sistemas trimestral | máximo 800,000 GTQ | 920,000 | sí | PA-22 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-23 | Pérdida operativa en tesorería trimestral | máximo 500,000 GTQ | 310,000 | no | — | Tesorería | 2026-10-06 |

Qué se hace con un exceso lo deciden el comité y la junta. Aquí solo se dice cuál no tiene plan ni aprobación.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

Un dato del reporte merece revisión: la fecha de reporte de LIM-22 (2026-10-16) es posterior a la fecha de corte de la prueba (2026-10-15). Es probable que sea un error de captura en la exportación. El motor la tomó tal cual.

La corrida quedó registrada como `2026-10-15-limit-check-1`, con 4 hallazgos. El texto mostrado está guardado en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado/corridas/salida-limit-check.md`.