# /criterio-security:security-setup seguridad/900777888-cooperativa-control-sintetica

Alexis quedó instalada sobre la Cooperativa Control Sintética (900777888) y corrió la primera ficha del periodo 2026-10. Hay un solo control sin evidencia: A.8.28, Codificación segura. El archivo de ese control es un borrador sin aprobar, así que no cuenta como evidencia.

- **Configuración:** quedó en `.criterio/seguridad/900777888/config.json`. Las columnas de la declaración de aplicabilidad, los sistemas, los terceros y los riesgos se reconocieron solas, sin mapeo.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/` en Markdown y PDF.
- **Archivos que no abrí:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, porque son credenciales, llaves o respaldos.
- **Fuera de lugar:** `80-revisiones/INC-CTL-101_revision.md` iría en `70-incidentes/`. No moví nada.
- **Ficha del periodo:** tiene 13 evidencias de controles, 4 revisiones de accesos y 3 evaluaciones de terceros.
- **Reporte:** el motor lo escribió en `estado-seguridad/900777888-cooperativa-control-sintetica/seguridad/2026-10/reporte-control-evidence.md`. Dice "nada abierto" en lo que procesa este comando.
- **Evidencias que vencen pronto:** según el reporte, la de A.8.16 vence el 2026-10-16 y las de A.8.7, A.8.8, A.8.13 y A.8.15 vencen el 2026-10-31.
- **Marca y reloj:** no dejé el archivo `_CRITERIO_SEGURIDAD.txt` y no creé la tarea programada, porque nadie los autorizó en esta sesión sin interfaz. Sin reloj, lo que toca cada día se corre a mano con `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`, y lo que te mostré está en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.