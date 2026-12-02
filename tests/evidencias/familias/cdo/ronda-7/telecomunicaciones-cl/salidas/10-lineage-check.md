# /criterio-data-quality:lineage-check 

Dos de los cuatro indicadores tienen el linaje cortado: en «Ingresos por servicios» y en «Líneas activas», el paso 2 no tiene sistema de origen. Los otros dos, «Cartera vencida» y «Margen operacional», no tienen pasos sin sistema.

Los términos (versión 1.6) ya estaban vigentes con la aceptación de la versión 1.4.0. No hizo falta registrar una aceptación nueva con el nombre de José Francisco Ñáñez. Nadie respondió preguntas y el motor no hizo ninguna.

# El linaje de cada cifra · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Biobío Sintéticas (76654321-7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ingresos por servicios»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Líneas activas»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Cartera vencida | 2 | — |
| Ingresos por servicios | 2 | 2 |
| Líneas activas | 2 | 2 |
| Margen operacional | 1 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

El reporte quedó en `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/calidad/2026-11/reporte-lineage-check.md`. La salida está en `corridas/salida-lineage-check.md` de la misma carpeta, y la corrida quedó registrada como `2026-11-25-lineage-check-1`.

El motor devolvió 14 hallazgos en el registro de la corrida. No sé a qué corresponde la diferencia con las 2 señales del reporte, y no la comprobé.

En el resultado, «Ingresos por servicios» y «Líneas activas» muestran 2 pasos sin sistema de origen. En «Lo que hay que atender» cada una aparece solo con el paso 2. No sé a qué se debe esa diferencia, y tampoco la comprobé. Decidir cuál cifra es la correcta le toca a quien firma el informe.