# /criterio-vulnerability:vuln-setup seguridad/900777888-cooperativa-control-sintetica

Guillermo quedó instalado para Cooperativa Control Sintética (900777888), con la configuración escrita, los términos aceptados y la primera ficha del periodo 2026-10 generada.

**Configuración.** Está en `.criterio/vulnerabilidades/900777888/config.json`. Los plazos de corrección salen de la política v3, sección 4: crítica 15 días, alta 30, media 90, baja 180. La ventana de escaneo es de 30 días, según la sección 5. No se publica en Rostrum. El estado se guarda en `estado-seguridad/900777888-cooperativa-control-sintetica`.

**Términos.** José Francisco Ñáñez aceptó la versión 1.6 el 2026-10-15. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-vulnerability-2.5.0-2026-10-15.md` y en `.pdf`. También dejé la marca `_CRITERIO_SEGURIDAD.txt` en la carpeta de documentos.

**Excluidos, sin abrir.** Son tres:
- `credenciales-vpn.txt`
- `servidor-web.pem`
- `respaldo-correo-2026-06-20.zip`

**Exportaciones del escáner.** Las tres exportaciones (`escaneo-2026-08-20`, `2026-09-20` y `2026-10-10`) se reconocieron completas, con el formato de Tenable. El catálogo KEV no es una exportación de activos, así que el aviso de que le falta `activo` no aplica.

**Fuera de lugar.** `80-revisiones/INC-CTL-101_revision.md` iría en `70-incidentes/`. No lo moví.

**Resultado de `vuln-sla` (periodo 2026-10, corte 2026-10-10).** El reporte dice "Nada abierto en lo que procesa este comando", y `compute` no marcó señales. La tabla trae tres vulnerabilidades abiertas:
- `ctl-app-01`, `TLS-DEBIL`, baja: lleva 256 días con plazo de 180, pero tiene excepción hasta 2026-12-31.
- `ctl-web-01`, `CVE-2099-11001`, baja: 5 días de 180.
- `ctl-web-01`, `CVE-2099-11003`, media: 5 días de 90.

El reporte quedó en `estado-seguridad/900777888-cooperativa-control-sintetica/vulnerabilidades/2026-10/reporte-vuln-sla.md`. Registré la corrida con `corrida`.

**Reloj.** No creé la tarea programada porque no hubo un sí explícito. Se corre a mano con `/criterio-vulnerability:vuln-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio.