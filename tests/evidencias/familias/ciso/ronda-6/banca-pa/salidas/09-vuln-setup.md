# /criterio-vulnerability:vuln-setup seguridad/15566543222013-banco-del-canal-sintetico

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**Carpeta:** solo había una candidata, ya marcada con `_CRITERIO_SEGURIDAD.txt`: `seguridad/15566543222013-banco-del-canal-sintetico` (Banco del Canal Sintético, RUC 15566543222013, con las carpetas de 00-referencia/ a 90-continuidad/). La tomé.

**Lo que no abro:**
- `00-referencia/credenciales-vpn.txt`: por el nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un .zip es una llave, una credencial o un respaldo.

**Archivos en otra carpeta (no moví nada):** según el motor, `80-revisiones/INC-BCN-101_revision.md`, `INC-BCN-102_revision.md` e `INC-BCN-103_revision.md` irían en `70-incidentes/`.

**Exportaciones del escáner:** reconocí las columnas de Tenable en `escaneo-2026-08-20.csv` (12 filas), `escaneo-2026-09-20.csv` (16) y `escaneo-2026-10-10.csv` (18). No falta ninguna columna y cada archivo trae la fecha en el nombre. `known_exploited_vulnerabilities.csv` es el catálogo KEV de CISA, no una exportación de hallazgos. Por eso no le asigné una columna de activo, aunque el motor la pidió.

**Respuestas que tomé de los documentos:**
- **Entidad:** Banco del Canal Sintético, RUC 15566543222013, Panamá (USD). Es la que ya fijó el setup de Alexis.
- **Periodo:** 2026-10.
- **Plazos:** crítica 15, alta 30, media 60 y baja 120 días calendario. Salen de `politica-gestion-vulnerabilidades.pdf`, página 1, sección 4.
- **Escáner:** Tenable Vulnerability Management, por sus columnas.
- **Catálogo KEV:** está en `50-escaneos/` como lo descargó la organización.
- **Frecuencia de escaneo:** 30 días. La sección 5 dice «al menos una vez al mes».
- **Publicar en Rostrum:** no.
- **Estado:** `estado-seguridad/15566543222013-banco-del-canal-sintetico`.
- **Marca:** la carpeta ya estaba marcada; no la volví a escribir.

**Términos (versión 1.6):** Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

Los aceptó José Francisco Ñáñez el 2026-10-15. Comprobante: `.criterio/terminos/aceptacion-criterio-vulnerability-1.6.0-2026-10-15.md` y `.pdf`.

**Configuración:** quedó en `.criterio/vulnerabilidades/15566543222013/config.json` y el motor la validó sin problemas.

---

# Las vulnerabilidades contra su plazo · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.6.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bcn-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 60 días | — | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bcn-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bcn-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en bcn-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en bcn-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 120 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| bcn-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 15 | — |
| bcn-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 120 | 2026-12-31 |
| bcn-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 60 | — |
| bcn-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| bcn-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 60 | 2026-09-30 |
| bcn-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| bcn-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 120 | — |
| bcn-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 60 | — |
| bcn-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 15 | — |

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

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie podía darlo. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.

La salida quedó en `estado-seguridad/15566543222013-banco-del-canal-sintetico/corridas/salida-vuln-setup.md` y la corrida quedó registrada como `2026-10-15-vuln-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.