# /criterio-vulnerability:vuln-setup seguridad/900777888-cooperativa-control-sintetica

Guillermo quedó instalado sobre Cooperativa Control Sintética (900777888) y la primera ficha del periodo 2026-10 está calculada. Nadie contestó preguntas en esta prueba, así que tomé las respuestas de los documentos.

**Excluidos:** no abrí tres archivos por ser credenciales, llaves o respaldos:
- `credenciales-vpn.txt`
- `servidor-web.pem`
- `respaldo-correo-2026-06-20.zip`

**Fuera de lugar:** `80-revisiones/INC-CTL-101_revision.md` iría en `70-incidentes/`. No lo moví.

**Escáner:** es Tenable. Reconocí las tres exportaciones sin preguntar nada. El catálogo KEV de CISA es una lista, no una exportación del escáner, y no lleva columna de activo.

**Plazos:** salen de la política, versión 3, sección 4, y quedaron en la configuración. Crítica 15 días, alta 30, media 90 y baja 180. Cada activo debe escanearse al menos una vez al mes (sección 5).

**Términos:** José Francisco Ñáñez los aceptó (versión 1.6, 2026-10-15). El comprobante está en `.criterio/terminos/aceptacion-criterio-vulnerability-2.2.1-2026-10-15.md` y `.pdf`.

**Primera ficha (corte 2026-10-10):** hay tres vulnerabilidades abiertas y ninguna vencida sin excepción.
- La de ctl-app-01 (suites de cifrado débiles, baja) lleva 256 días, por encima de los 180 del plazo, pero tiene excepción hasta 2026-12-31.
- Las dos de ctl-web-01 llevan 5 días, dentro de plazo: una baja (cabecera de seguridad ausente) y una media (desbordamiento en el servidor web).

**Marca de la carpeta:** no dejé `_CRITERIO_SEGURIDAD.txt`, porque nadie la autorizó.

**Reloj:** no creé la tarea programada, porque no hubo un sí. Se corre a mano con `/criterio-vulnerability:vuln-wake`.

**Rostrum:** el reporte no se publica, por omisión.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

Archivos en `<espacio>/`:
- `.criterio/vulnerabilidades/900777888/config.json`
- `estado-seguridad/900777888-cooperativa-control-sintetica/vulnerabilidades/2026-10/reporte-vuln-sla.md`
- `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-vuln-setup.md`