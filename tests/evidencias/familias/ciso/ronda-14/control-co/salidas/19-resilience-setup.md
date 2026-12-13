# /criterio-resilience:resilience-setup seguridad/900777888-cooperativa-control-sintetica

Amparo quedó instalada sobre Cooperativa Control Sintética (900777888), y la primera ficha del periodo 2026-10 salió sin señales.

**Configuración**
- **Carpeta y estado:** la carpeta ya estaba marcada con `_CRITERIO_SEGURIDAD.txt`, así que no la toqué. El estado queda en `estado-seguridad/900777888-cooperativa-control-sintetica`.
- **Plazos de contención:** crítica 4 h, alta 24 h, media 72 h, baja 168 h. La revisión posterior es a 15 días calendario. Salen de la política de respuesta a incidentes v2, secciones 5 y 7.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.5.0-2026-10-15.md` y `.pdf`.
- **Archivo de configuración:** `.criterio/resiliencia/900777888/config.json`.

**Matriz y calendario:** el motor reconoció la matriz de notificaciones y el calendario de continuidad sin necesidad de mapeo de columnas.

**Lo que no abrí:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, porque son credenciales, llaves o respaldos.

**Fuera de lugar:** `80-revisiones/INC-CTL-101_revision.md` el motor lo marca como si fuera de `70-incidentes/`. Lo procesé donde estaba y no moví nada.

**Primera ficha:** lleva un incidente (INC-CTL-101), dos notificaciones, una revisión y cinco pruebas de continuidad. La armé yo a mano desde los informes.

**Reporte `incident-timeline`:** no hay nada que atender. INC-CTL-101 (crítica) se contuvo en 3,50 h contra un plazo de 4,00 h. Se cerró el 2026-09-08 y la revisión posterior es del 2026-09-12. El reporte está en `estado-seguridad/900777888-cooperativa-control-sintetica/resiliencia/2026-10/reporte-incident-timeline.md`.

**Tarea diaria:** no la creé, porque nadie podía confirmarla en esta sesión. Se corre a mano con `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.