# /criterio-risk-events:kri-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré una aceptación nueva. No pasé ningún nombre al motor. En esta corrida no hubo preguntas. Calculé el periodo 2026-10, con corte al 2026-11-25.

# Cada indicador contra su umbral · Petrolera de los Llanos Orientales Sintética · periodo 2026-10

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Indicador en alerta sin acción registrada (`kri_alert_without_action`) | KRI-01 · Válvulas ilícitas por cada 100 km de oleoducto: dio 52, en su zona de alerta (40). No hay acción en la tabla de acciones ni en un acta. | Operaciones | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Indicador en alerta sin acción registrada (`kri_alert_without_action`) | KRI-12 · Bloqueos de las comunidades por mes: dio 19, en su zona de alerta (15). No hay acción en la tabla de acciones ni en un acta. | Asuntos corporativos | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Indicador sin valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación de campo | Gerencia comercial | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Indicador sin valor en el periodo (`kri_not_reported`) | KRI-22 · Producción diferida por pozo | Asuntos corporativos | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Válvulas ilícitas por 100 km | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad del SCADA de producción | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de campo | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de ventas en los 5 mayores compradores | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Bloqueos de las comunidades por mes | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Producción diferida por pozo | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

**No se pudo procesar:** nada. Todo lo que llegó se procesó.
**Fuentes:** `00-marco/indicadores_clave.xlsx`, `20-indicadores/valores_indicadores_2026-10.xlsx`, F-01 (families/criterio-cro/FUENTES.es.md).

El motor escribió el reporte en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/eventos/2026-10/reporte-kri-check.md`. La salida está en `corridas/salida-kri-check.md` de la misma carpeta de estado. Quedó registrada como `2026-11-25-kri-check-1`, con 12 hallazgos.

La primera llamada al motor no llevaba `--period` y no escribió el reporte. La repetí con `--period 2026-10` y ahí sí quedó.