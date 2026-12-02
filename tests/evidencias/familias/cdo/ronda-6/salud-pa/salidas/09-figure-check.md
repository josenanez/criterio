# /criterio-data-quality:figure-check 

Seis cifras del informe de junta de 2026-10 requieren atención. Dos no coinciden con su fuente, dos no tienen fuente y dos son de otro corte. Cuál es la correcta lo decide quien firma el informe.

# Cada cifra contra su fuente · Hospital del Istmo Sintético · periodo 2026-10

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | No coincide con su fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Facturación neta»: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al 2026-10-31. Diferencia de 120,000,000, más allá del 0.5 % | 120,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 6 |
| 2 | No coincide con su fuente al mismo corte, más allá de la tolerancia (`figure_differs_from_source`) | «Recaudo»: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al 2026-10-31. Diferencia de 100,000,000, más allá del 0.5 % | 100,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 10 |
| 3 | Sin fuente en el linaje ni en las cifras de la fuente (`figure_without_source`) | «Índice de satisfacción»: 8 | 8.10 | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Sin fuente en el linaje ni en las cifras de la fuente (`figure_without_source`) | «Índice de rotación de camas»: 4 | 4.20 | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Es la cifra de la fuente en otro corte (`cutoff_mismatch`) | «Cuentas por cobrar a aseguradoras»: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7,600,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 13 |
| 6 | Es la cifra de la fuente en otro corte (`cutoff_mismatch`) | «Glosas pendientes»: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1,180,000,000.00 | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras_fuente.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|
| Glosas pendientes | 2026-10-31 | 1,180,000,000 | 1,250,000,000 | otro corte |
| Pacientes atendidos | 2026-10-31 | 84,200 | 84,200 | coincide |
| Facturación neta | 2026-10-31 | 9,520,000,000 | 9,400,000,000 | distinta |
| Margen operacional | 2026-10-31 | 3,400,000,000 | 3,400,000,000 | coincide |
| Recaudo | 2026-10-31 | 5,100,000,000 | 5,000,000,000 | distinta |
| Cuentas por cobrar a aseguradoras | 2026-10-31 | 7,600,000,000 | 7,800,000,000 | otro corte |
| Costo por paciente | 2026-10-31 | 185,000 | 185,000 | coincide |
| Índice de satisfacción | 2026-10-31 | 8 | — | sin fuente |
| Índice de rotación de camas | 2026-10-31| 4 | — | sin fuente |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `20-informes/informe_junta_2026-10.pdf`, `30-calidad/cifras_fuente.xlsx`, y las fuentes técnicas F-01 y F-02.

Los términos ya estaban vigentes y aceptados a nombre de José Francisco Ñáñez el 2026-11-25. La corrida quedó registrada como `2026-11-25-figure-check-1`. Lo mostrado está en `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico/corridas/salida-figure-check.md`.