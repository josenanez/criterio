# /criterio-data-quality:lineage-check 

Linaje del periodo 2026-11: dos indicadores tienen un paso sin sistema de origen. Los términos (versión 1.6) ya estaban vigentes, así que no se pidió aceptarlos de nuevo.

# El linaje de cada cifra · Cooperativa de Ahorro Tungurahua Sintética · periodo 2026-11

**Entidad:** Cooperativa de Ahorro Tungurahua Sintética (1790765432001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.2.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Clientes activos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ventas netas»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Cartera vencida | 2 | — |
| Clientes activos | 2 | 2 |
| Margen operacional | 1 | — |
| Ventas netas | 2 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---
La corrida quedó registrada como `2026-11-25-lineage-check-1`. La salida está en `estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica/corridas/salida-lineage-check.md`.

**Nota sobre la tabla de resultado:** «Clientes activos» y «Ventas netas» muestran 2 pasos y 2 pasos sin sistema de origen. Las señales de arriba citan solo el paso 2 de cada uno. No decido cuál de las dos lecturas es la correcta: eso lo define quien firma el informe, con el linaje exportado a la vista.