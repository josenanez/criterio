# /criterio-vulnerability:vuln-setup seguridad/900777888-cooperativa-control-sintetica

Guillermo quedó instalado para Cooperativa Control Sintética (900777888). Los términos v1.6 están aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-15, y el primer reporte de plazos está generado.

**Configuración** (en `.criterio/vulnerabilidades/900777888/config.json`)
- **Plazos de corrección:** crítica 15, alta 30, media 90 y baja 180 días, tomados de la política de gestión de vulnerabilidades v3, sección 4.
- **Frecuencia de escaneo:** 30 días, porque la sección 5 de la política pide escanear al menos una vez al mes.
- **Escáner:** las tres exportaciones de `50-escaneos/` se reconocieron con las columnas de Tenable, así que registré Tenable como producto. Esa elección es mía, no viene de un documento.
- **Catálogo KEV:** `known_exploited_vulnerabilities.csv` no trae columna de activo. Es un catálogo, no una exportación de activos, y no hace falta mapearlo.
- **Publicación en Rostrum:** no. El idioma del informe es `es`.
- **Estado:** `estado-seguridad/900777888-cooperativa-control-sintetica`.
- **Marca:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta de la entidad.

**Excluido sin abrir**
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

`80-revisiones/INC-CTL-101_revision.md` iría en `70-incidentes/`. No lo moví.

**Primer reporte** (`vuln-sla`, periodo 2026-10, fecha de corte 2026-10-10): el reporte dice «Nada abierto en lo que procesa este comando» y lista tres vulnerabilidades abiertas.
- **ctl-app-01:** TLS-DEBIL, severidad baja, abierta desde 2026-02-01. Lleva 256 días con plazo de 180, pero tiene una excepción hasta 2026-12-31.
- **ctl-web-01:** CVE-2099-11001, baja, abierta desde 2026-10-10 (5 días, plazo 180).
- **ctl-web-01:** CVE-2099-11003, media, abierta desde 2026-10-10 (5 días, plazo 90).

**Reloj:** sin reloj, porque nadie respondió en esta sesión. A mano se corre con `/criterio-vulnerability:vuln-wake`.

El reporte está en `estado-seguridad/900777888-cooperativa-control-sintetica/vulnerabilidades/2026-10/reporte-vuln-sla.md`. El comprobante de los términos, en Markdown y PDF, está en `.criterio/terminos/`. La corrida quedó registrada como `2026-10-15-vuln-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.