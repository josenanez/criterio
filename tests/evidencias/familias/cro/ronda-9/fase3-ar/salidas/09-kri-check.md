# /criterio-risk-events:kri-check 

Corrí el reporte de `kri-check` del periodo 2026-09 para Banco de Argentina (sintetizado) y registré la corrida como `2026-10-15-kri-check-1`. Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.8.0), así que no registré ninguna aceptación nueva. Elegí el periodo 2026-09 yo mismo, porque el comando no lo traía.

## Lo que hay que atender

KRI-12 (Minutos indisponibilidad pagos) dio 145 en 2026-09, por encima de su umbral de alerta de 120. No tiene ninguna acción registrada, ni en la tabla de acciones ni en un acta. El responsable es VP Operaciones. La cita es `00-marco/indicadores_2026-09-30.xlsx` fila 3 y `20-indicadores/valores_2026-09-30.xlsx` fila 6.

## El resultado

| Indicador | Alerta | Límite | Valor | Zona | Acción |
|---|---|---|---|---|---|
| KRI-11 · Monto fraude externo digital | 95,000,000 | 120,000,000 | 148,000,000 | límite | sí |
| KRI-12 · Minutos indisponibilidad pagos | 120 | 180 | 145 | alerta | no |
| KRI-13 · Tasa de reprocesos manuales | 1.5 | 3 | 1.2 | normal | no |

Los tres indicadores son de tipo "mayor es peor". KRI-11 ya superó su límite, pero tiene una acción registrada. KRI-13 está en zona normal.

Todo lo que llegó se procesó y el reporte no hizo preguntas.

El reporte del motor está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/eventos/2026-09/reporte-kri-check.md`. Lo que le mostré a usted está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/corridas/salida-kri-check.md`.