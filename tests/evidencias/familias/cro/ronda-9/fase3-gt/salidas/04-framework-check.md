# /criterio-risk-appetite:framework-check 

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré una aceptación nueva. La corrida de `/framework-check` quedó registrada como `2026-10-15-framework-check-1`.

Corrió para Banco de Guatemala (sintetizado), periodo 2026-10, con fecha de corte 2026-10-15. El motor contó 4 hallazgos en total. Eso incluye una señal en el reporte y tres avisos de lo que no se pudo procesar.

**Lo que hay que atender**
- **LIM-23, pérdida operativa en tesorería trimestral (Gerencia Tesorería):** pasó su fecha de revisión. Tocaba el 2026-04-10, la última revisión fue el 2025-04-10 y el marco la pide cada 12 meses. Lleva 188 días de atraso. Sale de `00-marco/limites_2026-09-30.xlsx`, fila 4.

**El resultado**
- **Declaración de apetito:** no hay declaración registrada. Salen en blanco la revisión de la junta y la próxima revisión. Por eso no puedo decir si está vencida.
- **LIM-21 y LIM-22:** los dos tienen dueño. Gerencia Digital lleva LIM-21 y VP Operaciones lleva LIM-22. La próxima revisión de ambos es el 2027-05-20.

**Lo que no se pudo procesar**
- **Exposición de 2026-10:** ningún área la reportó para LIM-21, LIM-22 ni LIM-23. Falta en `10-exposicion/exposicion_2026-09-30.xlsx`.

No hice preguntas en esta corrida. El reporte del motor está en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado/apetito/2026-10/reporte-framework-check.md`.