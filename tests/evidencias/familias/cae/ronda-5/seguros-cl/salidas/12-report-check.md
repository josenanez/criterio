# /criterio-audit-work:report-check 

El motor encontró una diferencia entre el informe y los papeles. Corrí `report-check` para el periodo 2026-11, con fecha de corte 2026-11-24. Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.2.0 del plugin), así que no hizo falta pedir una aceptación nueva.

# El informe contra los papeles · Seguros Cordillera del Sur Sintéticos · periodo 2026-11

**Entidad:** Seguros Cordillera del Sur Sintéticos (96834567-2) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.2.0 · **Comando:** `report-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El informe trae un hallazgo, una prioridad o una cifra distinta a la de sus papeles (`report_differs_from_workpapers`) | TR-01 · H-02: el informe trae 540,000,000 y los papeles 450,000,000 | — | — | — | `20-trabajos/TR-01_credito-comercial/informe.pdf` · `20-trabajos/TR-01_credito-comercial/PT-02.pdf` |

## El resultado

| Trabajo | Programa aprobado | Pasos | Papeles | Pasos sin papel | Papeles sin revisión | Hallazgos | Informe |
|---|---|---|---|---|---|---|---|
| TR-01 | 2026-02-06 | 4 | 3 | P4 | PT-03 | 2 | 2026-04-30 |
| TR-02 | 2026-03-16 | 4 | 3 | — | — | 1 | 2026-05-29 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-trabajos/TR-01_credito-comercial/PT-02.pdf`
- `20-trabajos/TR-01_credito-comercial/informe.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

La salida quedó en `estado-auditoria/96834567-2-seguros-cordillera-del-sur-sinteticos/corridas/salida-report-check.md`. La corrida quedó registrada como `2026-11-24-report-check-1`. La decisión sobre la diferencia es del auditor.