# /criterio-data-quality:lineage-scan 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez), así que no hubo que registrarlos otra vez. El inventario no trae documentos nuevos, cambiados ni borrados desde la corrida anterior. Las cifras C-01, C-02 y C-03 del balancete ya estaban en la ficha del periodo con los mismos valores y el mismo corte del informe. Siguen abiertas las mismas cuatro señales.

# Qué cambió en la calidad · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Ariadna, versión 1.6.0 · **Comando:** `lineage-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «C-02» del informe 20-informes/balancete_2026-09-30.xlsx: el informe trae 3,890,000,000 y la fuente 3,820,000,000 al mismo corte, 2026-09-30: una diferencia de 70,000,000, más allá de la tolerancia del 0.5 % | 70.000.000,00 | — | — | `20-informes/balancete_2026-09-30.xlsx` · `30-linhagem/cifras-fonte_2026-09-30.xlsx` fila 3 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | DS-016: está marcado como dato crítico y ninguna regla de calidad lo mide | — | — | — | `40-qualidade/dados-criticos_2026-09-30.xlsx` fila 4 |
| 3 | Un paso del linaje de una cifra no tiene su sistema de origen (`lineage_broken`) | «C-03»: el paso (sin número) del linaje no tiene su conjunto de origen | — | — | — | `30-linhagem/linhagem_2026-09-30.xlsx` fila 4 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre DS-015: dio 98.1 en el periodo y su umbral es 99.8 | — | — | — | `40-qualidade/regras_2026-09-30.xlsx` fila 3 · `40-qualidade/resultados_2026-09-30.xlsx` fila 3 |

## El resultado

**Cifras de los informes en la ficha:** 3 · **Indicadores con linaje:** 3 · **Reglas de calidad:** 2.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/balancete_2026-09-30.xlsx`
- `30-linhagem/cifras-fonte_2026-09-30.xlsx`
- `30-linhagem/linhagem_2026-09-30.xlsx`
- `40-qualidade/dados-criticos_2026-09-30.xlsx`
- `40-qualidade/regras_2026-09-30.xlsx`
- `40-qualidade/resultados_2026-09-30.xlsx`
- Fuentes técnicas: F-01, F-02, F-03 (families/criterio-cdo/FUENTES.es.md)