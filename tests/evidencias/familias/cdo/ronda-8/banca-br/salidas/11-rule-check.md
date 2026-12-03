# /criterio-data-quality:rule-check 

# Las reglas de calidad · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Cliente.renda: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Risco | — | `30-calidad/dados-criticos.xlsx` fila 6 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Crédito.rating: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Risco | — | `30-calidad/dados-criticos.xlsx` fila 7 |
| 3 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Movimentação.valor: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 3 · `30-calidad/regras-qualidade-resultados.xlsx` fila 3 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Cliente.email: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 6 · `30-calidad/regras-qualidade-resultados.xlsx` fila 6 |
| 5 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Crédito.data_liberação, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Crédito | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 4 |
| 6 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Conta.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanças | — | `30-calidad/regras-qualidade-resultados.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Cliente.CPF | sí | 99 | 99.6 |
| RQ-02 | Movimentação.valor | sí | 98 | 96.1 |
| RQ-03 | Crédito.data_liberação | sí | 97 | sin corrida |
| RQ-04 | Fornecedor.email | no | 90 | sin corrida |
| RQ-12 | Cliente.email | no | 95 | 91 |
| RQ-22 | Conta.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Cliente.renda, Crédito.rating.

Los umbrales los fija la política de datos de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/dados-criticos.xlsx`
- `30-calidad/regras-qualidade-resultados.xlsx`
- Fuentes técnicas: F-01, F-03 (families/criterio-cdo/FUENTES.es.md)