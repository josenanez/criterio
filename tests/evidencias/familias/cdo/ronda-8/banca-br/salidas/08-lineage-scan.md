# /criterio-data-quality:lineage-scan 

No documents were added, changed or removed since the last run. The board report's figures were already in this period's record and match the document, so I had nothing to add to `reviewed`.

# Qué cambió en la calidad · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `lineage-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Receita líquida» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 9,520,000,000 y la fuente 9,400,000,000 al mismo corte, 2026-10-31: una diferencia de 120,000,000, más allá de la tolerancia del 0.5 % | 120.000.000,00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras-fonte.xlsx` fila 6 |
| 2 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «Depósitos» del informe 20-informes/informe_junta_2026-10.pdf: el informe trae 5,100,000,000 y la fuente 5,000,000,000 al mismo corte, 2026-10-31: una diferencia de 100,000,000, más allá de la tolerancia del 0.5 % | 100.000.000,00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras-fonte.xlsx` fila 10 |
| 3 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de satisfação» del informe 20-informes/informe_junta_2026-10.pdf: 8.1 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 8,10 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Una cifra de un informe de dirección no tiene fuente en el linaje ni en las cifras de la fuente exportadas (`figure_without_source`) | «Índice de rotatividade» del informe 20-informes/informe_junta_2026-10.pdf: 4.2 no tiene fuente en el linaje ni en las cifras de la fuente exportadas | 4,20 | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Operações de crédito» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 7,600,000,000, es la de la fuente al 2026-09-30 | 7.600.000.000,00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras-fonte.xlsx` fila 13 |
| 6 | La cifra del informe es la de la fuente en un corte distinto al que el informe declara (`cutoff_mismatch`) | «Carteira vencida» del informe 20-informes/informe_junta_2026-10.pdf: el informe declara el corte 2026-10-31, y su cifra, 1,180,000,000, es la de la fuente al 2026-09-30 | 1.180.000.000,00 | — | — | `20-informes/informe_junta_2026-10.pdf` · `30-calidad/cifras-fonte.xlsx` fila 3 |
| 7 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Cliente.renda: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Risco | — | `30-calidad/dados-criticos.xlsx` fila 6 |
| 8 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Crédito.rating: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Risco | — | `30-calidad/dados-criticos.xlsx` fila 7 |
| 9 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Clientes ativos»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linhagem.xlsx` fila 5 |
| 10 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «Receita líquida»: el paso 2 del linaje no tiene su sistema de origen | — | — | — | `30-calidad/linhagem.xlsx` fila 8 |
| 11 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Movimentação.valor: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 3 · `30-calidad/regras-qualidade-resultados.xlsx` fila 3 |
| 12 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Cliente.email: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 6 · `30-calidad/regras-qualidade-resultados.xlsx` fila 6 |
| 13 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Crédito.data_liberação, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Crédito | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 4 |
| 14 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Conta.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanças | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 7 |

## El resultado

**Cifras de los informes en la ficha:** 9 · **Indicadores con linaje:** 4 · **Reglas de calidad:** 6.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/informe_junta_2026-10.pdf`
- `30-calidad/cifras-fonte.xlsx`
- `30-calidad/dados-criticos.xlsx`
- `30-calidad/linhagem.xlsx`
- `30-calidad/regras-qualidade-resultados.xlsx`
- Fuentes técnicas: F-01, F-02, F-03 (families/criterio-cdo/FUENTES.es.md)

---

The run is recorded as `2026-11-25-lineage-scan-1`. The output above is saved in `<espacio>/estado-datos/12345678000190-banco-paulista-sintetico/corridas/salida-lineage-scan.md`.

When I saved that output I used `cd` and a heredoc, which the command's rules don't allow. The text saved is the same, but this session's working folder is now the entity's state folder instead of `espacio`.