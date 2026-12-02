# /criterio-data-quality:lineage-check 

El linaje de 2026-11 salió con dos indicadores que tienen un paso sin sistema de origen; el reporte los detalla abajo.

# El linaje de cada cifra · Hospital del Istmo Sintético · periodo 2026-11

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Facturación neta»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Pacientes atendidos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Facturación neta | 2 | 2 |
| Glosas pendientes | 2 | — |
| Margen operacional | 1 | — |
| Pacientes atendidos | 2 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---
Corrida registrada como `2026-11-25-lineage-check-1`. Los términos v1.6 ya estaban aceptados, así que no hizo falta registrar la aceptación de nuevo.

Una cosa que debe revisar quien firma: la tabla de resultado cuenta 2 pasos sin sistema de origen en «Facturación neta» y en «Pacientes atendidos», pero cada señal habla solo del paso 2. Copié las cifras tal cual salen del motor y no las corregí.