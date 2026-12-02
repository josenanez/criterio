# /criterio-data-quality:rule-check 

Los términos están vigentes (versión 1.6), así que el reporte salió sin pedir nueva aceptación. El reporte de las reglas de calidad de 2026-11 está guardado en el estado de la entidad.

# Las reglas de calidad · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Biobío Sintéticas (76654321-7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Suscriptor.dirección: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Fraude | — | `30-calidad/datos_criticos.xlsx` fila 6 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Suscriptor.segmento: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Fraude | — | `30-calidad/datos_criticos.xlsx` fila 7 |
| 3 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Consumo.valor: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 3 · `30-calidad/resultados_calidad.xlsx` fila 3 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Suscriptor.correo: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 6 · `30-calidad/resultados_calidad.xlsx` fila 4 |
| 5 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Línea.fecha_activación, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Facturación | — | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 6 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Factura.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanzas | — | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Suscriptor.documento | sí | 99 | 99.6 |
| RQ-02 | Consumo.valor | sí | 98 | 96.1 |
| RQ-03 | Línea.fecha_activación | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Suscriptor.correo | no | 95 | 91 |
| RQ-22 | Factura.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Suscriptor.dirección, Suscriptor.segmento.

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

---
Corrida registrada como `2026-11-25-rule-check-1`.

Dos aclaraciones sobre cómo corrió:
- Los términos ya estaban vigentes, así que no registré ninguna aceptación a nombre de José Francisco Ñáñez.
- El texto guardado en `salida-rule-check.md` es el reporte con la línea introductoria, sin esta nota final ni la línea de corrida registrada.