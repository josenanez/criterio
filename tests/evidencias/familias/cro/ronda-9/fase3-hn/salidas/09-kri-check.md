# /criterio-risk-events:kri-check 

Revisé los indicadores clave de 2026-09 contra sus umbrales. Hay uno en alerta sin acción registrada, KRI-52. Los umbrales los fija el marco de apetito, no el agente.

- **Términos:** están vigentes y la aceptación de José Francisco Ñáñez (2026-10-15) ya estaba registrada, así que no hubo que registrarla de nuevo.
- **Periodo:** la configuración fija 2026-09. El argumento no traía periodo, así que usé ese.
- **KRI-52, minutos de indisponibilidad de pagos:** dio 145 contra una alerta de 120 y un límite de 180. No hay acción en la tabla de acciones ni en un acta. El responsable es VP Operaciones.
- **KRI-51, monto de fraude externo digital:** dio 3,700,000 contra un límite de 3,000,000, es decir, está en la zona de límite. Sí tiene acción registrada.
- **KRI-53, tasa de reprocesos manuales:** dio 1.2 contra una alerta de 1.5, en zona normal.

El reporte del motor está en `estado-riesgos/9500000005-banco-de-honduras-sintetizado/eventos/2026-09/reporte-kri-check.md`. Lo copié tal cual, con dos líneas de introducción, en `corridas/salida-kri-check.md`.

La corrida quedó registrada como `2026-10-15-kri-check-1`, con 3 hallazgos. Todo lo que llegó se procesó y el motor no hizo preguntas.