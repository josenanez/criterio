# /criterio-data-quality:rule-check 

Los términos (v1.6) ya estaban vigentes, así que seguí sin pedir una aceptación nueva. Pasé `--today 2026-11-25` a cada llamada del motor que la acepta.

# Las reglas de calidad · Hospital del Istmo Sintético · periodo 2026-11

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Paciente.alergias: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Calidad | — | `30-calidad/datos_criticos.xlsx` fila 7 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Paciente.diagnóstico: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Calidad | — | `30-calidad/datos_criticos.xlsx` fila 6 |
| 3 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Atención.valor: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 3 · `30-calidad/resultados_calidad.xlsx` fila 3 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Paciente.correo: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 6 · `30-calidad/resultados_calidad.xlsx` fila 4 |
| 5 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Atención.fecha_egreso, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Servicios clínicos | — | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 6 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Factura.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanzas | — | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Paciente.documento | sí | 99 | 99.6 |
| RQ-02 | Atención.valor | sí | 98 | 96.1 |
| RQ-03 | Atención.fecha_egreso | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Paciente.correo | no | 95 | 91 |
| RQ-22 | Factura.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Paciente.diagnóstico, Paciente.alergias.

Los umbrales los fija la política de datos de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-calidad/datos_criticos.xlsx`
- `30-calidad/reglas_calidad.xlsx`
- `30-calidad/resultados_calidad.xlsx`
- Fuentes técnicas: F-01, F-03 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-rule-check-1`. El reporte está en `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico/calidad/2026-11/reporte-rule-check.md`. La salida está en `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico/corridas/salida-rule-check.md`.