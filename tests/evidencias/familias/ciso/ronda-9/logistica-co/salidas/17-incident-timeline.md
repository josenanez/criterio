# /criterio-resilience:incident-timeline 

Tres incidentes de la ficha piden atención: dos contenidos o sin contener fuera del plazo de su severidad y uno cerrado sin revisión posterior.

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. Corrí el motor con `--today 2026-10-15`.

**Lo que hay que atender**
- **INC-OLC-102**, acceso indebido a una cuenta privilegiada (severidad alta): se contuvo en 30 horas y la política da 24.
- **INC-OLC-106**, malware en una estación de finanzas (severidad alta): se detectó el 2026-09-28T16:45 y no tiene contención registrada. La política da 24 horas.
- **INC-OLC-105**, correo de suplantación (severidad baja): se cerró el 2026-08-25 sin revisión posterior. La política da 15 días y van 36.

**Lo que no se pudo procesar:** el motor excluyó `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, y no se abrieron.

El reporte no hizo preguntas en esta corrida.

Quién actúa sobre estos tres incidentes lo decide una persona. Yo no notifico, no declaro ni cierro incidentes y no ejecuto pruebas ni restauraciones.

La corrida quedó registrada como `2026-10-15-incident-timeline-1`, con 8 hallazgos. El reporte completo está en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/resiliencia/2026-10/reporte-incident-timeline.md`. Lo que te mostré está guardado, tal cual, en `corridas/salida-incident-timeline.md` de esa misma carpeta.