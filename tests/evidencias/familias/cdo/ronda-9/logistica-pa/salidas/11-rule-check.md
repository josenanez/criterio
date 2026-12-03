# /criterio-data-quality:rule-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar la aceptación. Este es el reporte de las reglas de calidad del periodo 2026-11, con corte al 2026-11-25.

# Las reglas de calidad · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Destinatario.dirección: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Seguridad de la carga | — | `30-calidad/datos_criticos.xlsx` fila 6 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Envío.estado: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Seguridad de la carga | — | `30-calidad/datos_criticos.xlsx` fila 7 |
| 3 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Envío.valor_flete: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 3 · `30-calidad/resultados_calidad.xlsx` fila 3 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Remitente.correo: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 6 · `30-calidad/resultados_calidad.xlsx` fila 4 |
| 5 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Envío.fecha_entrega, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Transporte | — | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 6 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Factura.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanzas | — | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Remitente.documento | sí | 99 | 99.6 |
| RQ-02 | Envío.valor_flete | sí | 98 | 96.1 |
| RQ-03 | Envío.fecha_entrega | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Remitente.correo | no | 95 | 91 |
| RQ-22 | Factura.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Destinatario.dirección, Envío.estado.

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

La corrida quedó registrada como `2026-11-25-rule-check-1`.