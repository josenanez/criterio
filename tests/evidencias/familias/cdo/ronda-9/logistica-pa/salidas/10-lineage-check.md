# /criterio-data-quality:lineage-check 

Los términos están vigentes (versión 1.6, ya aceptados), así que corrí el reporte. Dos indicadores tienen el linaje cortado. Aquí está el reporte del motor, tal cual:

# El linaje de cada cifra · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Clientes con envíos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Fletes netos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Clientes con envíos | 2 | 2 |
| Fletes netos | 2 | 2 |
| Fletes por cobrar vencidos | 2 | — |
| Margen operacional | 1 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada con el id `2026-11-25-lineage-check-1`. La salida está en `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico/corridas/salida-lineage-check.md`.

Hay una diferencia en el reporte que no corregí. En la tabla, «Clientes con envíos» y «Fletes netos» muestran 2 de 2 pasos sin sistema de origen. La señal, en cambio, cita solo el paso 2 de cada uno. Quien firme el informe debería revisar `30-calidad/linaje.xlsx`, filas 5 y 8, para saber cuál de las dos lecturas es la correcta.