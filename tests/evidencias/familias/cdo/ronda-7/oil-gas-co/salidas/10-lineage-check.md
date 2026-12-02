# /criterio-data-quality:lineage-check 

Dos indicadores tienen un paso del linaje sin sistema de origen: «Compradores activos» y «Ventas de crudo y gas».

# El linaje de cada cifra · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Compradores activos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ventas de crudo y gas»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Cartera vencida de compradores | 2 | — |
| Compradores activos | 2 | 2 |
| Margen operacional | 1 | — |
| Ventas de crudo y gas | 2 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-lineage-check-1`.

Hay una cosa que no cuadra: los términos ya estaban vigentes (versión 1.6, aceptada con la 1.4.0), así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez. Este comando no la registra; eso lo hace `/criterio-data-quality:lineage-setup`.