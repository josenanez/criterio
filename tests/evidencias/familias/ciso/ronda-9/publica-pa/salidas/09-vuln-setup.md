# /criterio-vulnerability:vuln-setup seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**Carpeta:** solo encontré una, `seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`, y la tomé. Ya tenía la marca `_CRITERIO_SEGURIDAD.txt` y las diez subcarpetas, así que no hizo falta volver a marcarla.

**Lo que no abrí:**
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un archivo .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un .zip es una llave, una credencial o un respaldo.

**Sugerencia de estructura (no moví nada):** las tres revisiones `80-revisiones/INC-CAT-10{1,2,3}_revision.md` deberían estar en `70-incidentes/`.

**Respuestas que tomé de los documentos**, porque es una prueba sin interfaz:
- **Entidad:** Autoridad de Catastro del Istmo (sintética), identificación 15578901222021, Panamá. Es la misma que ya había fijado el setup de Alexis.
- **Periodo:** 2026-10.
- **Plazos de corrección:** crítica 10 días, alta 30, media 60 y baja 120, en días calendario desde la primera detección. Salen de la sección 4 de `00-referencia/politica-gestion-vulnerabilidades.pdf`.
- **Escáner:** Tenable Vulnerability Management. En las tres exportaciones se reconocieron todas las columnas: `asset.name`, `definition.cve`, `definition.name`, `severity`, `definition.cvss4.base_score`, `first_observed` y `last_seen`. Por eso no tuve que agregar columnas a la configuración.
- **Catálogo KEV:** `known_exploited_vulnerabilities.csv`, en el formato de CISA. El motor preguntó por la columna de activo, pero el archivo es el catálogo y no una exportación del escáner, así que esa pregunta no aplica.
- **Frecuencia de escaneo:** 30 días, porque la sección 5 de la política pide escanear «al menos una vez al mes».
- **Publicar en Rostrum:** no.
- **Dónde guardo lo que encuentro:** `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-vulnerability-2.0.1-2026-10-15.md` y `.pdf`.

**Configuración:** quedó en `.criterio/vulnerabilidades/15578901222021/config.json` y la validación no encontró problemas.

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito a la tarea programada. Se corre a mano con `/criterio-vulnerability:vuln-wake`.

El motor encontró 9 señales en el periodo. Este reporte solo muestra las de los plazos. Las 5 restantes no se muestran aquí: 1 `kev_past_due`, 2 `vuln_closed_without_rescan` y 2 `asset_not_scanned`. Salen con `/criterio-vulnerability:kev-check` y `/criterio-vulnerability:scan-coverage`.

---

# Las vulnerabilidades contra su plazo · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cat-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 60 días | — | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cat-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 10 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cat-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 10 días | — | — | 15 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en cat-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en cat-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** critica 10 días · alta 30 días · media 60 días · baja 120 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| cat-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 10 | — |
| cat-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 120 | 2026-12-31 |
| cat-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 60 | — |
| cat-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| cat-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 60 | 2026-09-30 |
| cat-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| cat-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 120 | — |
| cat-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 60 | — |
| cat-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 10 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.xlsx`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.