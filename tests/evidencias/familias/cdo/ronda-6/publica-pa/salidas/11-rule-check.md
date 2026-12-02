# /criterio-data-quality:rule-check 

Los términos vigentes (v1.6) ya estaban aceptados, así que no registré una aceptación nueva. Corrí `rule-check` para el periodo 2026-11 con corte 2026-11-25.

# Las reglas de calidad · Autoridad de Trámites del Istmo Sintética · periodo 2026-11

**Entidad:** Autoridad de Trámites del Istmo Sintética (155799876-2-2022) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Dato crítico sin ninguna regla de calidad | Ciudadano.dirección | Control interno | `30-calidad/datos_criticos.xlsx` fila 6 |
| 2 | Dato crítico sin ninguna regla de calidad | Trámite.estado | Control interno | `30-calidad/datos_criticos.xlsx` fila 7 |
| 3 | Resultado bajo el umbral | RQ-02 sobre Trámite.valor_tasa: dio 96.1 y su umbral es 98 | — | `reglas_calidad.xlsx` fila 3 · `resultados_calidad.xlsx` fila 3 |
| 4 | Resultado bajo el umbral | RQ-12 sobre Ciudadano.correo: dio 91 y su umbral es 95 | — | `reglas_calidad.xlsx` fila 6 · `resultados_calidad.xlsx` fila 4 |
| 5 | Regla sobre dato crítico sin resultado en el periodo | RQ-03 sobre Trámite.fecha_resolución | Recaudo | `reglas_calidad.xlsx` fila 4 |
| 6 | Regla sobre dato crítico sin resultado en el periodo | RQ-22 sobre Recaudo.saldo | Finanzas | `reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Ciudadano.cédula | sí | 99 | 99.6 |
| RQ-02 | Trámite.valor_tasa | sí | 98 | 96.1 |
| RQ-03 | Trámite.fecha_resolución | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Ciudadano.correo | no | 95 | 91 |
| RQ-22 | Recaudo.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Ciudadano.dirección, Trámite.estado.

Los umbrales los fija la política de datos de la organización. Todo lo que llegó se procesó, y en esta corrida no hubo preguntas.

La salida quedó en `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica/corridas/salida-rule-check.md`. La corrida quedó registrada como `2026-11-25-rule-check-1`.