# /criterio-security:third-parties 

Los tres terceros críticos del registro no tienen ninguna evaluación de seguridad registrada. Los términos estaban vigentes (versión 1.6), así que el comando pudo correr.

| Tercero | Servicio | Evaluación que pide el registro |
|---|---|---|
| PRV-GUA-01 | Autorización y compensación | cada 183 días |
| PRV-GUA-02 | Hosting Cloud IaaS | cada 183 días |
| PRV-GUA-03 | Envío tokens autenticación | cada 366 días |

Los tres casos vienen de `00-referencia/terceros_2026-09-30.xlsx`, filas 2 a 4. El reporte no encontró documentos de evaluación en `30-terceros/` y dice que todo lo que llegó se procesó. No hay fechas, resultados ni días de atraso que mostrar, porque no hay evaluación de la que calcularlos.

- **Términos:** el comando no me pidió que registrara la aceptación de José Francisco Ñáñez. El motor ya los marcaba vigentes, con aceptación en la versión 2.1.0, y no corrí ningún registro nuevo.
- **Fecha de corte:** corrí todo con `--today 2026-10-15`, el periodo es 2026-10 y no hubo preguntas.
- **Reporte y corrida:** el reporte lo escribió el motor. Guardé la salida completa en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-third-parties.md`. La corrida quedó registrada como `2026-10-15-third-parties-1`; el motor la cuenta con 8 hallazgos y no me dijo cuáles son.

Si hay evaluaciones hechas, deben entrar a `30-terceros/` para que el reporte las tome. Si no las hay, la decisión de evaluarlos es de una persona.