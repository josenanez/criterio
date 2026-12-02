# /criterio-treasury:payment-check 

Áurea revisó los 4 pagos del programa de septiembre de 2026 (corte 2026-09-30) de Transportes del Chaco (sintéticos). Uno tiene un aprobador que no está en la matriz de firmas.

Los términos (v1.6) ya estaban vigentes y aceptados, así que no registré la aceptación a nombre de José Francisco Ñáñez. Nadie respondió preguntas y el reporte no hizo ninguna.

# Los pagos y quién los aprueba · periodo 2026-09

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Cita |
|---|---|---|---|---|---|
| 1 | `signatory_without_authority` | Pago P-3: lo aprobó Carlos Paz, que no está en la matriz de firmas | 144.000.000,00 | Carlos Paz | `2026-09/60-tesoreria/programa-pagos.csv` fila 4 |

## El resultado

| Pago | Fecha | Beneficiario | Valor | Aprobado por | Pide |
|---|---|---|---|---|---|
| P-1 | 2026-10-08 | Proveedor de servicios | 60.000.000,00 | Ana Ruiz | 1 |
| P-2 | 2026-10-09 | Arrendador | 96.000.000,00 | Ana Ruiz | 1 |
| P-3 | 2026-10-10 | Proveedor de tecnología | 144.000.000,00 | Carlos Paz | 1 |
| P-4 | 2026-10-12 | Contratista de obra | 360.000.000,00 | Luis Mora, Sofía León | 2 |

Todo lo que llegó se procesó. La única fuente es `2026-09/60-tesoreria/programa-pagos.csv`.

La corrida quedó registrada como `2026-10-06-payment-check-1` y el motor reportó 3 hallazgos. El reporte solo muestra una señal en pantalla. Los 3 hallazgos salen del conteo del motor y no los desglosé.

El texto mostrado está en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-payment-check.md`. El reporte del motor está en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/tesoreria/2026-09/reporte-payment-check.md`.

Áurea no aprueba, no rechaza ni retiene pagos. Solo muestra cuáles cumplen la política.