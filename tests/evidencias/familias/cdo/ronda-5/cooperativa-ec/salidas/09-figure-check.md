# /criterio-data-quality:figure-check 

Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-25 (versión 1.6). De las nueve cifras del informe de junta 2026-10, seis necesitan atención. La decisión sobre cuál es la correcta es de quien firma el informe.

# Cada cifra contra su fuente · Cooperativa de Ahorro Tungurahua Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Tolerancia de la política de datos:** 0.5 %

**Lo que hay que atender**

| # | Señal | Indicador | Detalle |
|---|---|---|---|
| 1 | No coincide con su fuente al mismo corte (`figure_differs_from_source`) | Ventas netas | El informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31. Diferencia de 120,000,000, más allá de la tolerancia. Fuente: `30-calidad/cifras_fuente.xlsx` fila 6. |
| 2 | No coincide con su fuente al mismo corte (`figure_differs_from_source`) | Depósitos | El informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31. Diferencia de 100,000,000, más allá de la tolerancia. Fuente: `30-calidad/cifras_fuente.xlsx` fila 10. |
| 3 | Sin fuente en el linaje ni en las cifras exportadas (`figure_without_source`) | Índice de satisfacción | El reporte lo muestra como 8 en la tabla de resultados y como 8.10 en la señal. |
| 4 | Sin fuente en el linaje ni en las cifras exportadas (`figure_without_source`) | Índice de rotación | El reporte lo muestra como 4 en la tabla de resultados y como 4.20 en la señal. |
| 5 | Es la cifra de otro corte (`cutoff_mismatch`) | Colocaciones | El informe declara el corte 2026-10-31 y trae 7,600,000,000. Esa es la cifra de la fuente al 2026-09-30. Fuente: fila 13. |
| 6 | Es la cifra de otro corte (`cutoff_mismatch`) | Cartera vencida | El informe declara el corte 2026-10-31 y trae 1,180,000,000. Esa es la cifra de la fuente al 2026-09-30. Fuente: fila 3. |

**El resultado**

| Indicador | En el informe | En la fuente | Estado |
|---|---|---|---|
| Cartera vencida | 1,180,000,000 | 1,250,000,000 | otro corte |
| Clientes activos | 84,200 | 84,200 | coincide |
| Ventas netas | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 3,400,000,000 | 3,400,000,000 | coincide |
| Depósitos | 5,100,000,000 | 5,000,000,000 | distinta |
| Colocaciones | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo de adquisición | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 8 | — | sin fuente |
| Índice de rotación | 4 | — | sin fuente |

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Las preguntas que hizo:** ninguna en esta corrida.
**Fuentes:** `20-informes/informe_junta_2026-10.pdf`, `30-calidad/cifras_fuente.xlsx`, F-01 y F-02 (`families/criterio-cdo/FUENTES.es.md`).

La salida quedó en `estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica/corridas/salida-figure-check.md`. La corrida quedó registrada como `2026-11-25-figure-check-1`, con 14 hallazgos. El reporte completo del motor está en `estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica/calidad/2026-11/reporte-figure-check.md`.

En el archivo de salida, la línea de introducción y el reporte van tal cual. Lo que le muestro arriba es una versión resumida en formato distinto.