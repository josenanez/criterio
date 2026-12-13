# /criterio-resilience:resilience-setup seguridad/901555123-banco-cordillera-sintetico

Amparo quedó instalada sobre Banco Cordillera (sintético), y el primer reporte de línea de tiempo marca tres cosas para atender.

**Lo que atender**
- **INC-BCO-102** (alta): se contuvo en 30 horas y la política da 24.
- **INC-BCO-106** (alta): se detectó el 2026-09-28 a las 16:45 y no tiene contención registrada. La política da 24 horas.
- **INC-BCO-105**: se cerró el 2026-08-25 y no tiene revisión posterior. La política da 10 días y van 41.

**Lo que dejé hecho**
- **Carpeta:** `seguridad/901555123-banco-cordillera-sintetico`, que ya estaba marcada.
- **Plazos:** los tomé de la política de respuesta a incidentes. La contención es de 4 horas para crítica, 24 para alta, 72 para media y 168 para baja. La revisión posterior es de 10 días calendario.
- **Matriz y calendario:** la matriz de notificaciones y el calendario de continuidad los procesa el motor directamente.
- **Términos:** quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-15. El comprobante está en `.criterio/terminos/`, en Markdown y PDF.
- **Ficha del periodo 2026-10:** lleva 6 incidentes, 3 revisiones y 4 pruebas de continuidad. Está en `estado-seguridad/…/resiliencia/2026-10/ficha.json`.
- **Salida registrada:** guardé lo que muestro aquí en `corridas/salida-resilience-setup.md` y registré la corrida.

**Lo que no abrí:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, porque el motor los excluye. Las 3 revisiones de `80-revisiones/` están fuera de lugar, pero no moví nada.

**Sin reloj:** nadie confirmó la tarea programada en esta sesión y no la creé. Se corre a mano con `/criterio-resilience:resilience-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.