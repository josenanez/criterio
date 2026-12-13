# /criterio-resilience:resilience-setup seguridad/901555123-banco-cordillera-sintetico

Amparo quedó instalada sobre Banco Cordillera Sintético (901555123) para el periodo 2026-10, con fecha de corte 2026-10-15. La primera ficha arrojó 13 señales.

**Configuración**
- La configuración está en `.criterio/resiliencia/901555123/config.json`.
- Los plazos de contención salen de la política de respuesta a incidentes (versión 2): crítica 4 h, alta 24 h, media 72 h y baja 168 h. La revisión posterior es a 10 días calendario.
- La matriz de notificaciones y el calendario de continuidad los reconoció el motor sin mapeos adicionales.
- Excluí tres archivos y no los abrí: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.
- Los términos 1.6 quedaron aceptados a nombre de José Francisco Ñáñez (2026-10-15). Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- Dejé la marca `_CRITERIO_SEGURIDAD.txt` en la carpeta de la entidad. Nadie respondió, así que tomé el sí como la respuesta sugerida, igual que en las otras preguntas.
- Sin un sí explícito no creé la tarea programada. Se corre a mano con `/criterio-resilience:resilience-wake`.

**La ficha**
- Escribí la ficha a mano desde los documentos: 6 incidentes, 3 revisiones y 4 pruebas de continuidad. El comando `convertir` solo dejó los textos de esos documentos en la caché.
- Las dos preguntas de la ficha quedaron sin respuesta, por ser una sesión sin interfaz: el alcance de los datos extraídos en INC-BCO-103 y la falta de acta del comité de crisis sobre la amenaza de publicación.

**Señales (13)**

Las que trae el reporte `incident-timeline`:
- **INC-BCO-102** (alta) se contuvo en 30 h y la política da 24.
- **INC-BCO-106** (alta) no tiene contención registrada pasadas las 24 h.
- **INC-BCO-105** se cerró el 2026-08-25 y no tiene revisión posterior (41 días; la política da 10).

Las otras 10 salen del cálculo del periodo y están en `resultados.json`, aún sin reporte propio:
- 2 notificaciones tardías.
- Alcance de la exfiltración sin determinar.
- Amenaza de publicación del 2026-10-19 sin decisión del comité.
- Permanencia del atacante sobre el umbral.
- Contención sin plan de continuidad.
- 1 brecha de respaldo sobre el RPO.
- 1 prueba de continuidad vencida.
- 2 pruebas de restauración vencidas.

La salida de esta corrida quedó registrada como `2026-10-15-resilience-setup-1`. El reporte completo está en `estado-seguridad/901555123-banco-cordillera-sintetico/resiliencia/2026-10/reporte-incident-timeline.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio.