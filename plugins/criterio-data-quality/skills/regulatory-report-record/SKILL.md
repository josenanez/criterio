---
name: regulatory-report-record
description: "Los reportes a los supervisores: cada uno contra su fecha límite y cada cifra reportada contra la de la contabilidad, con la tolerancia de la metodología. Úsalo al revisar el calendario de reportes regulatorios o una cifra transmitida que no coincide. Regulatory reporting, supervisory reports, reconciliation to the books."
---

# Los reportes a los supervisores

En `40-reportes/`:

| Archivo | Qué es | Columnas |
|---|---|---|
| `calendario.*` | Cada reporte con su fecha límite y la fecha en que se transmitió | reporte, fecha_limite; supervisor, transmitido, responsable, formato |
| `cifras.*` | Cada rubro reportado con el valor de la contabilidad al mismo corte | reporte, rubro, valor_reportado, valor_contable; fuente |

| Lo que encuentra | Señal |
|---|---|
| Un reporte transmitido después de su fecha límite, o vencido sin transmitir | `regulatory_report_late` |
| Un reporte sin transmitir que vence dentro de `regulatory.warning_days` (10 por defecto) | `regulatory_report_due` |
| Una cifra reportada que difiere de la contable más que `methodology.tolerance_pct` | `regulatory_figure_differs` |

El calendario lo lleva la organización con los formatos de su supervisor; el agente no lo deduce de la norma.

## Lo que no se hace

No se corrige ni se retransmite un reporte: la diferencia se muestra con su cita y la persona decide.
