# /criterio-data-quality:rule-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no registré una aceptación nueva. El periodo es 2026-11, el que trae la configuración.

# Las reglas de calidad · Constructora de la Sabana Sintética · periodo 2026-11

**Entidad:** Constructora de la Sabana Sintética (901888567) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.5.1 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Comprador.dirección: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Control de obra | — | `30-calidad/datos_criticos.xlsx` fila 6 |
| 2 | Un dato marcado como crítico no tiene ninguna regla de calidad (`critical_data_without_rule`) | Obra.avance: está marcado como dato crítico y ninguna regla de calidad lo mide | — | Control de obra | — | `30-calidad/datos_criticos.xlsx` fila 7 |
| 3 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-02 sobre Pago.valor: dio 96.1 en el periodo y su umbral es 98 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 3 · `30-calidad/resultados_calidad.xlsx` fila 3 |
| 4 | El resultado de una regla de calidad en el periodo está bajo su umbral (`quality_rule_below_threshold`) | RQ-12 sobre Comprador.correo: dio 91 en el periodo y su umbral es 95 | — | — | — | `30-calidad/reglas_calidad.xlsx` fila 6 · `30-calidad/resultados_calidad.xlsx` fila 4 |
| 5 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-03 sobre Unidad.fecha_escritura, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Proyectos | — | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 6 | Una regla de calidad sobre un dato crítico no tiene resultado en el periodo (`quality_rule_not_run`) | RQ-22 sobre Encargo.saldo, un dato crítico: no tiene resultado en el periodo 2026-11 | — | Finanzas | — | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Comprador.documento | sí | 99 | 99.6 |
| RQ-02 | Pago.valor | sí | 98 | 96.1 |
| RQ-03 | Unidad.fecha_escritura | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Comprador.correo | no | 95 | 91 |
| RQ-22 | Encargo.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Comprador.dirección, Obra.avance.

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

La corrida quedó registrada como `2026-11-25-rule-check-1`. La salida que le mostré está en `estado-datos/901888567-constructora-de-la-sabana-sintetica/corridas/salida-rule-check.md`.