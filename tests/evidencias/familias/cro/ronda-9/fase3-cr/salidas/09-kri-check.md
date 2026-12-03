# /criterio-risk-events:kri-check 

Casandra revisó los tres indicadores de 2026-09 contra sus umbrales. Hay uno en alerta sin acción registrada. Los términos 1.6 ya estaban vigentes, así que no registré ninguna aceptación nueva. Corrí todo con `--today 2026-10-15`.

**Lo que hay que atender**
- **KRI-32 · Minutos indisponibilidad pagos:** dio 145, en zona de alerta (umbral 120, límite 180). No hay una acción registrada en la tabla de acciones ni en un acta. Responsable: VP Operaciones.

**El resultado**

| Indicador | Valor | Alerta | Límite | Zona | Acción |
|---|---|---|---|---|---|
| KRI-31 · Monto fraude externo digital | 74,000,000 | 47,500,000 | 60,000,000 | límite | sí |
| KRI-32 · Minutos indisponibilidad pagos | 145 | 120 | 180 | alerta | no |
| KRI-33 · Tasa de reprocesos manuales | 1.2 | 1.5 | 3 | normal | no |

KRI-31 supera su límite, pero ya tiene acción registrada, por eso no entra en lo que hay que atender. Los umbrales los fija el marco de apetito de la organización. Todo lo que llegó se procesó, y el motor no hizo preguntas.

El reporte quedó en `<estado>/eventos/2026-09/reporte-kri-check.md`. Mostré aquí el texto tal cual lo escribió el motor. Lo guardé en `estado-riesgos/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-kri-check.md` y registré la corrida como `2026-10-15-kri-check-1`.