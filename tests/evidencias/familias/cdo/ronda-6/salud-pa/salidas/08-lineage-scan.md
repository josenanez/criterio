# /criterio-data-quality:lineage-scan 

No había nada nuevo en la carpeta desde la corrida anterior. El informe de junta ya estaba en la ficha con sus nueve cifras, así que lo de abajo es lo que sigue pendiente. En las señales 3 y 4, la columna «Qué» muestra el valor redondeado. El valor que trae el informe es el de la columna «Monto».

# Qué cambió en la calidad · Hospital del Istmo Sintético · periodo 2026-10

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `lineage-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Facturación neta» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Recaudo» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de satisfacción» del informe 20-informes/informe_junta_2026-10.pdf: 8 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8.10 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de rotación de camas» del informe 20-informes/informe_junta_2026-10.pdf: 4 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4.20 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Cuentas por cobrar a aseguradoras» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Glosas pendientes» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |
| 7 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Paciente.alergias: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Calidad | — | `30-calidad/datos_criticos.xlsx` fila 7 |
| 8 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Paciente.diagnóstico: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Calidad | — | `30-calidad/datos_criticos.xlsx` fila 6 |
| 9 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Facturación neta»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 8 |
| 10 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Pacientes atendidos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linaje.xlsx` fila 5 |
| 11 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-01 sobre Paciente.documento, un dato crítico: no tiene resultado en el periodo 2026-10 | — | Atención al usuario | — | `30-calidad/reglas_calidad.xlsx` fila 2 |
| 12 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-02 sobre Atención.valor, un dato crítico: no tiene resultado en el periodo 2026-10 | — | Facturación | — | `30-calidad/reglas_calidad.xlsx` fila 3 |
| 13 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Atención.fecha_egreso, un dato crítico: no tiene resultado en el periodo 2026-10 | — | Servicios clínicos | — | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 14 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Factura.saldo, un dato crítico: no tiene resultado en el periodo 2026-10 | — | Finanzas | — | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

**Cifras de los informes en la ficha:** 9 · **Indicadores con linaje:** 4 · **Reglas de calidad:** 6.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras_fuente.xlsx`
- `30-calidad/datos_criticos.xlsx`
- `30-calidad/linaje.xlsx`
- `30-calidad/reglas_calidad.xlsx`
- Fuentes técnicas: F-01, F-02, F-03 (families/criterio-cdo/FUENTES.es.md)