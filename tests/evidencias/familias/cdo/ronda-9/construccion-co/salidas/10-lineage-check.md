# /criterio-data-quality:lineage-check 

Linaje revisado para el periodo 2026-11: dos indicadores tienen pasos sin sistema de origen. El detalle es el del reporte.

# El linaje de cada cifra · Constructora de la Sabana Sintética · periodo 2026-11

**Entidad:** Constructora de la Sabana Sintética (901888567) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `lineage-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Compradores activos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 2 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Ventas escrituradas»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |

## El resultado

| Indicador | Pasos | Pasos sin sistema de origen |
|---|---|---|
| Compradores activos | 2 | 2 |
| Cuotas vencidas | 2 | — |
| Margen de obra | 1 | — |
| Ventas escrituradas | 2 | 2 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/linaje.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-lineage-check-1`, y la salida completa está en `estado-datos/901888567-constructora-de-la-sabana-sintetica/corridas/salida-lineage-check.md`.

Dos cosas que debe revisar quien firma:
- **Términos:** el motor ya los daba por vigentes (versión 1.6, aceptada con la 1.5.1). Por eso no registré una aceptación nueva a nombre de José Francisco Ñáñez; este comando no la registra.
- **Tabla del resultado:** en «Compradores activos» y «Ventas escrituradas» aparecen 2 pasos sin sistema de 2 pasos. Las señales dicen que solo falla el paso 2. Es una diferencia dentro del propio reporte. No la corregí.