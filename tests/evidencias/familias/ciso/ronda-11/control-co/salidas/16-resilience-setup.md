# /criterio-resilience:resilience-setup seguridad/900777888-cooperativa-control-sintetica

Amparo quedó instalada sobre Cooperativa Control Sintética (900777888, CO), periodo 2026-10. No hubo nadie a quien preguntar, así que tomé cada respuesta de los documentos.

- **Excluido, sin abrir:**
  - `00-referencia/credenciales-vpn.txt`, por ser una credencial.
  - `10-controles/A.8.24_certificados/servidor-web.pem`, por ser una llave.
  - `90-continuidad/respaldo-correo-2026-06-20.zip`, por ser un respaldo.
- **Fuera de lugar:** `80-revisiones/INC-CTL-101_revision.md`; el motor sugiere que iría en `70-incidentes/`. No lo moví.
- **Plazos (política de respuesta a incidentes, versión 2):**
  - Contención: crítica 4 h, alta 24 h, media 72 h, baja 168 h.
  - Revisión posterior: 15 días calendario.
- **Matriz de notificaciones:** Superintendencia Financiera (crítica, 24 h), Autoridad de protección de datos (datos personales, 72 h), Clientes afectados (72 h) y Comité de riesgos (todos, 48 h).
- **Términos:** los de la versión 1.6 quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.2.1-2026-10-15.md` y en el `.pdf`.
- **Marca de carpeta:** no dejé `_CRITERIO_SEGURIDAD.txt`, porque nadie la autorizó.
- **Primera ficha (2026-10):** 1 incidente, 1 revisión y 5 pruebas.
  - **Incidente:** INC-CTL-101 (crítica) se contuvo en 3,50 h frente a 4 h. Su revisión fue el 2026-09-12, dentro de los 15 días desde el cierre del 2026-09-08.
  - **Notificaciones:** la de la Superintendencia Financiera se hizo en su tope exacto, 2026-09-04T09:10. La del Comité de riesgos se hizo el 2026-09-03T15:10. Ambas salen a tiempo.
  - **Pruebas:**
    - Core: vence el 2026-10-30, y su último resultado fue «con observaciones».
    - Centro de datos alterno: vence el 2026-11-06.
    - Correo: vence el 2026-11-18.
    - Base de clientes: vence el 2026-12-28.
    - Plan de continuidad: vence el 2027-03-15.
- **Reporte:** el reporte de `incident-timeline` dice «Nada abierto en lo que procesa este comando».
- **Reloj:** no creé la tarea programada porque nadie confirmó la hora. A mano se corre con `/criterio-resilience:resilience-wake`.

El reporte está en `estado-seguridad/900777888-cooperativa-control-sintetica/resiliencia/2026-10/reporte-incident-timeline.md`. La configuración quedó en `.criterio/resiliencia/900777888/config.json`. La salida de esta corrida está en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-resilience-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.