# /criterio-data-quality:rule-check 

Los términos (v1.6) ya estaban vigentes, así que no hizo falta registrar una aceptación nueva. Corrí el reporte con `--today 2026-11-25`.

# Las reglas de calidad · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Ariadna, versión 1.4.0 · **Comando:** `rule-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Dato crítico sin regla (`critical_data_without_rule`) | Comprador.cupo: está marcado como crítico y ninguna regla lo mide | HSE | `30-calidad/datos_criticos.xlsx` fila 6 |
| 2 | Dato crítico sin regla (`critical_data_without_rule`) | Pozo.estado: está marcado como crítico y ninguna regla lo mide | HSE | `30-calidad/datos_criticos.xlsx` fila 7 |
| 3 | Resultado bajo el umbral (`quality_rule_below_threshold`) | RQ-02 sobre Despacho.valor: dio 96.1 y su umbral es 98 | — | `30-calidad/reglas_calidad.xlsx` fila 3 · `30-calidad/resultados_calidad.xlsx` fila 3 |
| 4 | Resultado bajo el umbral (`quality_rule_below_threshold`) | RQ-12 sobre Comprador.correo: dio 91 y su umbral es 95 | — | `30-calidad/reglas_calidad.xlsx` fila 6 · `30-calidad/resultados_calidad.xlsx` fila 4 |
| 5 | Regla sobre dato crítico sin corrida (`quality_rule_not_run`) | RQ-03 sobre Pozo.fecha_inicio_producción: sin resultado en 2026-11 | Yacimientos | `30-calidad/reglas_calidad.xlsx` fila 4 |
| 6 | Regla sobre dato crítico sin corrida (`quality_rule_not_run`) | RQ-22 sobre Factura.saldo: sin resultado en 2026-11 | Finanzas | `30-calidad/reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado del periodo |
|---|---|---|---|---|
| RQ-01 | Comprador.documento | sí | 99 | 99.6 |
| RQ-02 | Despacho.valor | sí | 98 | 96.1 |
| RQ-03 | Pozo.fecha_inicio_producción | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Comprador.correo | no | 95 | 91 |
| RQ-22 | Factura.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Comprador.cupo, Pozo.estado.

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

La corrida quedó registrada como `2026-11-25-rule-check-1`. Guardé la salida en `corridas/salida-rule-check.md`.

Quité del texto que se muestra aquí la columna «Monto» (vacía en todas las filas) y la de «Días» (también vacía). Eso solo acorta la tabla. El archivo guardado es el reporte tal como lo escribió el motor, con ambas columnas.

El motor registró 14 hallazgos en la corrida. El reporte lista 6 señales, y no sé de dónde sale la diferencia.