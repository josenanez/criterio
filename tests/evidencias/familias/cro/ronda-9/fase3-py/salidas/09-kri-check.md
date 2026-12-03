# /criterio-risk-events:kri-check 

Términos vigentes (versión 1.6) y periodo 2026-09, tomado de la configuración.

# Cada indicador contra su umbral · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Indicador en alerta sin acción registrada (`kri_alert_without_action`) | KRI-42 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120). No hay acción en la tabla de acciones ni en un acta. | VP Operaciones | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-41 · Monto fraude externo digital | mayor es peor | 665,000,000 | 840,000,000 | 1,036,000,000 | límite | sí |
| KRI-42 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-43 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

**No se pudo procesar:** nada, todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `00-marco/indicadores_2026-09-30.xlsx`, `20-indicadores/valores_2026-09-30.xlsx`, F-01 (families/criterio-cro/FUENTES.es.md).

La corrida quedó registrada como `2026-10-15-kri-check-1`. El reporte lo escribió el motor, y la salida está en `estado-riesgos/9400000004-banco-de-paraguay-sintetizado/corridas/salida-kri-check.md`.