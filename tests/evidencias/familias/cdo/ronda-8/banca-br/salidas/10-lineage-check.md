# /criterio-data-quality:lineage-check 

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré una aceptación nueva. Dos indicadores tienen el linaje cortado: un paso sin sistema de origen.

# El linaje de cada cifra · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Clientes ativos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linhagem.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Receita líquida»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linhagem.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Carteira vencida | 2 | — |
| Clientes ativos | 2 | 2 |
| Margem operacional | 1 | — |
| Receita líquida | 2 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linhagem.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-lineage-check-1`. El motor devolvió 14 hallazgos en el registro, frente a las 2 señales del reporte, y no sé por qué la cifra es otra. La salida mostrada está en `estado-datos/12345678000190-banco-paulista-sintetico/corridas/salida-lineage-check.md`.