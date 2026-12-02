# /criterio-data-quality:rule-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. El reporte tiene 6 señales abiertas, y la corrida quedó registrada.

# Las reglas de calidad · Hospital del Istmo Sintético · periodo 2026-11

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Agente:** Ariadna 1.4.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Dato crítico sin regla | Paciente.alergias | Calidad | `30-calidad/datos_criticos.xlsx` fila 7 |
| 2 | Dato crítico sin regla | Paciente.diagnóstico | Calidad | `30-calidad/datos_criticos.xlsx` fila 6 |
| 3 | Bajo el umbral | RQ-02 sobre Atención.valor: dio 96.1 y el umbral es 98 | — | `reglas_calidad.xlsx` fila 3 · `resultados_calidad.xlsx` fila 3 |
| 4 | Bajo el umbral | RQ-12 sobre Paciente.correo: dio 91 y el umbral es 95 | — | `reglas_calidad.xlsx` fila 6 · `resultados_calidad.xlsx` fila 4 |
| 5 | Regla de dato crítico sin corrida | RQ-03 sobre Atención.fecha_egreso | Servicios clínicos | `reglas_calidad.xlsx` fila 4 |
| 6 | Regla de dato crítico sin corrida | RQ-22 sobre Factura.saldo | Finanzas | `reglas_calidad.xlsx` fila 7 |

## El resultado

| Regla | Dato | Crítico | Umbral | Resultado |
|---|---|---|---|---|
| RQ-01 | Paciente.documento | sí | 99 | 99.6 |
| RQ-02 | Atención.valor | sí | 98 | 96.1 |
| RQ-03 | Atención.fecha_egreso | sí | 97 | sin corrida |
| RQ-04 | Proveedor.correo | no | 90 | sin corrida |
| RQ-12 | Paciente.correo | no | 95 | 91 |
| RQ-22 | Factura.saldo | sí | 99 | sin corrida |

**Datos críticos sin regla:** Paciente.diagnóstico, Paciente.alergias.

Los umbrales los fija la política de datos de la organización.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `30-calidad/datos_criticos.xlsx`, `30-calidad/reglas_calidad.xlsx`, `30-calidad/resultados_calidad.xlsx`. Fuentes técnicas: F-01 y F-03.

El motor guardó el reporte completo en `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico/calidad/2026-11/reporte-rule-check.md`. El texto de arriba es un resumen. La copia de la salida está en `corridas/salida-rule-check.md`, y la corrida quedó con el id `2026-11-25-rule-check-1`.