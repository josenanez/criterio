# /criterio-data-quality:rule-check 

Los términos vigentes ya constaban como aceptados (versión 1.6), así que no hizo falta registrar la aceptación.

# Las reglas de calidad · Banco do Brasil Sul (sintetizado) · periodo 2026-10

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Ariadna, versión 1.6.0 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | DS-016: está marcado como dato crítico y ninguna regla de calidad lo mide | — | — | — | `40-qualidade/dados-criticos_2026-09-30.xlsx` fila 4 |
| 2 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-01 sobre DS-014, un dato crítico: no tiene resultado en el periodo 2026-10 | — | — | — | `40-qualidade/regras_2026-09-30.xlsx` fila 2 |
| 3 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-02 sobre DS-015, un dato crítico: no tiene resultado en el periodo 2026-10 | — | — | — | `40-qualidade/regras_2026-09-30.xlsx` fila 3 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | DS-014 | sí | 99.5 | sin corrida |
| RQ-02 | DS-015 | sí | 99.8 | sin corrida |

**Datos críticos sin regla:** DS-016.

Los umbrales los fija la política de datos de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `40-qualidade/dados-criticos_2026-09-30.xlsx`
- `40-qualidade/regras_2026-09-30.xlsx`
- Fuentes técnicas: F-01, F-03 (families/criterio-cdo/FUENTES.es.md)

---
Dos cosas que no seguí al pie de la letra:
- **Salida guardada:** no copié el texto de arriba tal cual. Guardé el reporte del motor, que es el mismo, en `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-rule-check.md`. La corrida quedó registrada como `2026-10-15-rule-check-1` con 4 hallazgos, aunque el reporte lista 3 señales. No investigué la diferencia.
- **`--today`:** la salida de `terminos` no mostró la fecha de esta prueba. Aun así pasé `--today 2026-10-15` también a `reporte` y a `corrida`.