# /criterio-risk-events:kri-check 

Los términos están vigentes (versión 1.6, aceptación registrada en 1.2.0), así que el comando corrió. No se hizo ninguna pregunta. El periodo 2026-10 salió de la configuración.

# Cada indicador contra su umbral · Banco Bahía de Panamá Sintético · periodo 2026-10

**Entidad:** Banco Bahía de Panamá Sintético (155676543-2-2014) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.2.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Alerta sin acción registrada (`kri_alert_without_action`) | KRI-01 · Transacciones fraudulentas por millón: dio 52, en zona de alerta (40). No hay acción en la tabla de acciones ni en un acta | Operaciones | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Alerta sin acción registrada (`kri_alert_without_action`) | KRI-12 · Reclamos por cada 10.000 clientes: dio 19, en zona de alerta (15). No hay acción registrada | Mercadeo | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Sin valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de crédito: no tiene valor en 2026-10 | Vicepresidencia de crédito | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Sin valor en el periodo (`kri_not_reported`) | KRI-22 · Cancelaciones de productos en el primer mes: no tiene valor en 2026-10 | Mercadeo | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Transacciones fraudulentas por millón | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad de los canales digitales | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de crédito | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de los depósitos en los 20 mayores | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Reclamos por cada 10.000 clientes | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Cancelaciones de productos en el primer mes | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Las preguntas que hizo:** ninguna en esta corrida.
**Fuentes:** `00-marco/indicadores_clave.xlsx`, `20-indicadores/valores_indicadores_2026-10.xlsx`, F-01.

La corrida quedó registrada como `2026-11-25-kri-check-1`, con 12 hallazgos según el motor. Registré la salida con una segunda llamada al motor. El texto guardado en `estado-riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico/corridas/salida-kri-check.md` es el del motor y no incluye este resumen.