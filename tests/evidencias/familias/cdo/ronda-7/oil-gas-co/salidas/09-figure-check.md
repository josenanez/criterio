# /criterio-data-quality:figure-check 

Los términos están vigentes. José Francisco Ñáñez los aceptó el 2026-11-25. Seis cifras del informe de junta 2026-10 requieren atención. Cuál es la correcta lo decide quien firma el informe.

# Cada cifra contra su fuente · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | La cifra no coincide con su fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Ventas de crudo y gas»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31. Diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | La cifra no coincide con su fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Regalías pagadas»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31. Diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Una cifra no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de satisfacción»: 8 no tiene fuente | 8,10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Una cifra no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de producción diferida»: 4 no tiene fuente | 4,20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | La cifra es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Inversión en perforación»: el informe declara el corte 2026-10-31 y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7.600.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | La cifra es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Cartera vencida de compradores»: el informe declara el corte 2026-10-31 y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1.180.000.000,00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador (informe de junta 2026-10, corte 2026-10-31) | En el informe | En la fuente | Estado |
|---|---|---|---|
| Cartera vencida de compradores | 1,180,000,000 | 1,250,000,000 | otro corte |
| Compradores activos | 84,200 | 84,200 | coincide |
| Ventas de crudo y gas | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 3,400,000,000 | 3,400,000,000 | coincide |
| Regalías pagadas | 5,100,000,000 | 5,000,000,000 | distinta |
| Inversión en perforación | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo de levantamiento por barril | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 8 | — | sin fuente |
| Índice de producción diferida | 4 | — | sin fuente |

Lo que no se pudo procesar: todo lo que llegó se procesó. Preguntas que hizo: ninguna.

**Fuentes:** `20-informes/informe_junta_2026-10.pdf`, `30-calidad/cifras_fuente.xlsx`, F-01 y F-02 (`families/criterio-cdo/FUENTES.es.md`).

La corrida quedó registrada como `2026-11-25-figure-check-1`. Lo mostrado está en `corridas/salida-figure-check.md` y el reporte del motor en `calidad/2026-11/reporte-figure-check.md`.