# /criterio-data-quality:figure-check 

Los términos (versión 1.6) ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-25. De las 9 cifras del informe de junta de octubre, 3 coinciden con su fuente, 2 difieren, 2 son de otro corte y 2 no tienen fuente.

# Cada cifra contra su fuente · Autoridad de Trámites del Istmo Sintética · periodo 2026-11

**Entidad:** Autoridad de Trámites del Istmo Sintética (155799876-2-2022) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | No coincide con la fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Ingresos por tasas y derechos»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31. Diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | No coincide con la fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Recaudo»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31. Diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Sin fuente en el linaje ni en las cifras de la fuente (`figure_without_source`) | «Índice de satisfacción»: 8 no tiene fuente | 8.10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Sin fuente en el linaje ni en las cifras de la fuente (`figure_without_source`) | «Índice de rotación de personal»: 4 no tiene fuente | 4.20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Es la cifra de la fuente en un corte distinto al declarado (`cutoff_mismatch`) | «Transferencias recibidas»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | Es la cifra de la fuente en un corte distinto al declarado (`cutoff_mismatch`) | «Tasas por cobrar vencidas»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Informe | Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|---|
| `informe_junta_2026-10.pdf` | Tasas por cobrar vencidas | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| `informe_junta_2026-10.pdf` | Ciudadanos atendidos | 2026-10-31 | 84,200 | 84,200 | coincide |
| `informe_junta_2026-10.pdf` | Ingresos por tasas y derechos | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| `informe_junta_2026-10.pdf` | Superávit operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| `informe_junta_2026-10.pdf` | Recaudo | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| `informe_junta_2026-10.pdf` | Transferencias recibidas | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| `informe_junta_2026-10.pdf` | Costo por trámite | 2026-10-31 | 185,000 | 185,000 | coincide |
| `informe_junta_2026-10.pdf` | Índice de satisfacción | 2026-10-31 | 8 | — | sin fuente |
| `informe_junta_2026-10.pdf` | Índice de rotación de personal | 2026-10-31 | 4 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-figure-check-1`, con 14 hallazgos. La salida está en `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica/corridas/salida-figure-check.md`.

Esta versión de la tabla de señales omite la columna «Responsable» y la columna «Días», que en el reporte del motor van vacías.