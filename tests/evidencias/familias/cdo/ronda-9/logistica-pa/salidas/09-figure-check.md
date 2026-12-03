# /criterio-data-quality:figure-check 

Seis señales abiertas en el informe de junta 2026-10: dos cifras no coinciden con su fuente, dos no tienen fuente y dos son de otro corte. Cuál es la correcta lo decide quien firma el informe.

# Cada cifra contra su fuente · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | La cifra no coincide con su fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Fletes netos»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31: diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | Ídem (`figure_differs_from_source`) | «Recaudo contra entrega»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31: diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Cifra sin fuente en el linaje ni en las cifras de la fuente (`figure_without_source`) | «Índice de satisfacción»: 8.1 | 8.10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Ídem (`figure_without_source`) | «Índice de rotación del inventario en bodega»: 4.2 | 4.20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | La cifra es la de la fuente en otro corte (`cutoff_mismatch`) | «Contenedores movilizados»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | Ídem (`cutoff_mismatch`) | «Fletes por cobrar vencidos»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Fletes por cobrar vencidos | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Clientes con envíos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Fletes netos | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recaudo contra entrega | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Contenedores movilizados | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por envío | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8.1 | — | sin fuente |
| Índice de rotación del inventario en bodega | 2026-10-31 | 4.2 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

---
Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25), así que no hubo que registrarlos de nuevo. El reporte completo está en `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico/calidad/2026-11/reporte-figure-check.md`. La corrida quedó registrada como `2026-11-25-figure-check-1`.