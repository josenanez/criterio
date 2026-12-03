# /criterio-risk-appetite:limit-check 

Los términos de esta versión (1.6) ya estaban aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-15, así que no volví a registrarlos.

Hay tres señales para atender: dos exposiciones excedidas y un reporte fuera de plazo.

# Cada exposición contra su límite · Banco de Argentina (sintetizado) · periodo 2026-09

**Fecha de corte:** 2026-10-15 · **Agente:** Severo, versión 1.8.0 · **Comando:** `limit-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Exposición sobre el límite, sin plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | LIM-11 · Pérdida por fraude digital trimestral: la exposición de 2026-09 es 148,000,000 ARS y el límite máximo es 120,000,000 | 28.000.000,00 | Gerencia Digital | — | `00-marco/limites_2026-09-30.xlsx` fila 2 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 5 |
| 2 | Exposición sigue excedida y el plan de acción venció sin cerrarse (`breach_plan_overdue`) | LIM-12 · Pérdida por fallas de sistemas trimestral: 92,000,000 frente a un máximo de 80,000,000; PA-12 venció el 2026-10-10 sin cerrarse | 12.000.000,00 | Tecnología | 5 | `00-marco/limites_2026-09-30.xlsx` fila 3 · `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 · `10-exposicion/planes_2026-09-30.xlsx` fila 3 |
| 3 | Reporte de exposición después del plazo del marco (`exposure_report_late`) | LIM-12: Operaciones reportó el 2026-10-16; el marco da 8 días después del cierre, hasta el 2026-10-08 | — | Operaciones | 8 | `10-exposicion/exposicion_2026-09-30.xlsx` fila 6 |

## El resultado

**Plazo del marco para reportar:** 8 días después del cierre, hasta el 2026-10-08.

| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |
|---|---|---|---|---|---|---|---|
| LIM-11 | Pérdida por fraude digital trimestral | máximo 120,000,000 ARS | 148,000,000 | sí | — | Canales digitales | 2026-10-07 |
| LIM-12 | Pérdida por fallas de sistemas trimestral | máximo 80,000,000 ARS | 92,000,000 | sí | PA-12 · vence 2026-10-10 · Vencido · Comité de riesgos | Operaciones | 2026-10-16 |
| LIM-13 | Pérdida operativa en tesorería trimestral | máximo 50,000,000 ARS | 31,000,000 | no | — | Tesorería | 2026-10-06 |

Qué se hace con un exceso lo deciden el comité y la junta: aquí se dice cuál no tiene plan ni aprobación.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- `10-exposicion/exposicion_2026-09-30.xlsx`
- `10-exposicion/planes_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-limit-check-1`. El reporte está en `apetito/2026-09/reporte-limit-check.md` y la salida mostrada en `corridas/salida-limit-check.md`.

El reporte de LIM-12 dice que Operaciones reportó el 2026-10-16, un día después de la fecha de corte de esta prueba (2026-10-15). Es el dato tal como viene en la exportación y no lo corregí. Conviene que el área lo confirme.