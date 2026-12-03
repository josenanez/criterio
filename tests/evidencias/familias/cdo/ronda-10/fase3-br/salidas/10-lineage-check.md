# /criterio-data-quality:lineage-check 

Los términos de la versión 1.6 ya estaban vigentes y aceptados en la 1.6.0, así que no hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez. En esta corrida de prueba el linaje de C-03 aparece cortado.

# El linaje de cada cifra · Banco do Brasil Sul (sintetizado) · periodo 2026-10

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Ariadna, versión 1.6.0 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «C-03»: el paso (sin número) del linaje no tiene su conjunto de origen | — | — | — | `30-linhagem/linhagem_2026-09-30.xlsx` fila 4 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| C-01 | 1 | — |
| C-02 | 1 | — |
| C-03 | 1 | 4 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-linhagem/linhagem_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La salida quedó en `corridas/salida-lineage-check.md` dentro de la carpeta de estado. La corrida quedó registrada como `2026-10-15-lineage-check-1`, con 4 hallazgos.

La columna «Pasos sin sistema de origen» de C-03 muestra 4 y la tabla de «Lo que hay que atender» señala la fila 4 del archivo de linaje. Esa lectura no coincide con que C-03 tenga 1 paso, y el reporte no lo aclara.