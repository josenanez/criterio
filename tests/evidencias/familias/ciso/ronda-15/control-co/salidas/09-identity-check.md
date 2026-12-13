# /criterio-security:identity-check 

Los términos estaban vigentes (versión 1.6, ya aceptada), así que no hubo que registrar ninguna aceptación. Corrí el reporte de `identity-check` del periodo 2026-10 con fecha de corte 2026-10-15.

**Resultado:** no hay nada abierto en este comando.
- **Invitados:** hay 2, `auditor_externo_ctl_test#EXT#@ctl.test` y `consultor_erp_ctl_test#EXT#@ctl.test`. Los dos tienen patrocinador y vencimiento, y su último inicio de sesión fue el 2026-10-01 y el 2026-09-22.
- **Accesos remotos de terceros:** hay 2. Soporte del core es de TI y vence el 2027-03-31. Mantenimiento de climatización es de OT y vence el 2027-01-31. Los dos tienen aprobador.
- **Agente de IA:** hay 1, el Asistente de reportes. Tiene dueño, identidad, permisos de solo lectura y registro de actividad.
- **Sin procesar:** el motor excluyó 3 archivos por ser credenciales, llaves o respaldos (`credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`). No los abrí.

El reporte no trae una matriz de facultades de pago, así que no puedo decir nada sobre identidades que inicien y aprueben pagos. No inventé esa parte.

Guardé la salida en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-identity-check.md`. Registré la corrida como `2026-10-15-identity-check-1`, con 0 hallazgos.