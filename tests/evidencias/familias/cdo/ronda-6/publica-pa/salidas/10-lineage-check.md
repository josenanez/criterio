# /criterio-data-quality:lineage-check 

Dos indicadores tienen el linaje cortado en el periodo 2026-11: «Ciudadanos atendidos» e «Ingresos por tasas y derechos». Lo que decida sobre ellos es de quien firma el informe.

# El linaje de cada cifra · Autoridad de Trámites del Istmo Sintética · periodo 2026-11

**Entidad:** Autoridad de Trámites del Istmo Sintética (155799876-2-2022) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ciudadanos atendidos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ingresos por tasas y derechos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Ciudadanos atendidos | 2 | 2 |
| Ingresos por tasas y derechos | 2 | 2 |
| Superávit operacional | 1 | — |
| Tasas por cobrar vencidas | 2 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---
Los términos ya estaban vigentes (versión 1.6), así que no registré ninguna aceptación nueva. El reporte quedó en `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica/calidad/2026-11/reporte-lineage-check.md`. La salida y la corrida quedaron registradas con el id `2026-11-25-lineage-check-1`.