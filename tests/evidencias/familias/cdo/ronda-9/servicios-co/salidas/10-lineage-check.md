# /criterio-data-quality:lineage-check 

Hay dos indicadores con pasos del linaje sin sistema de origen; el reporte los detalla.

# El linaje de cada cifra · Consultores del Eje Cafetero Sintéticos · periodo 2026-11

**Entidad:** Consultores del Eje Cafetero Sintéticos (901888789) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Clientes con proyectos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Honorarios netos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Cartera vencida de clientes | 2 | — |
| Clientes con proyectos | 2 | 2 |
| Honorarios netos | 2 | 2 |
| Margen de proyectos | 1 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

Los términos ya estaban vigentes (versión 1.6, aceptada en 1.5.1), así que no hizo falta registrar una aceptación nueva. La corrida quedó registrada como `2026-11-25-lineage-check-1`.