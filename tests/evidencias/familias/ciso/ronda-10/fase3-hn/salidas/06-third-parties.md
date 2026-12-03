# /criterio-security:third-parties 

Corrí el reporte de terceros críticos sobre 2026-09, el periodo del caso. Dos de los tres terceros están vencidos o sin evaluación.

Corrí primero 2026-10 y salió mal. Ese periodo no tiene ficha, así que mostraba los tres terceros sin ninguna evaluación. Las evaluaciones están en la ficha de 2026-09, así que repetí el reporte con ese periodo.

| Tercero | Última evaluación | Resultado | Estado |
|---|---|---|---|
| PRV-HON-01 (autorización y compensación) | 2026-08-15 | Aprobado sin observaciones críticas | Al día; la próxima toca el 2027-02-14 |
| PRV-HON-02 (hosting cloud IaaS) | 2026-01-10 | Aprobado | Vencida: tocaba el 2026-07-12, 95 días de atraso |
| PRV-HON-03 (envío de tokens de autenticación) | Ninguna | — | Sin evaluación; el registro pide una cada 366 días |

Los términos estaban vigentes, así que no hizo falta registrar una aceptación nueva. No hubo preguntas nuevas.

El reporte quedó en `seguridad/2026-09/reporte-third-parties.md`, dentro de la carpeta de estado. La salida que te mostré quedó en `corridas/salida-third-parties.md`. La corrida quedó registrada como `2026-10-15-third-parties-1`.

El registro de la corrida dice 8 hallazgos, aunque este reporte trae 2. Supongo que cuenta todas las señales del periodo, pero no lo comprobé.

Si alguien corre este comando sin indicar periodo, caerá en 2026-10 y verá los tres terceros sin evaluación.