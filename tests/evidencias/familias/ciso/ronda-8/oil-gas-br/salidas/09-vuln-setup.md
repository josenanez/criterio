# /criterio-vulnerability:vuln-setup seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

**Carpeta:** encontré una sola, `seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`. Ya tiene la marca `_CRITERIO_SEGURIDAD.txt` (Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155) y las carpetas de la 00-referencia/ a la 90-continuidad/. Tomé el sí sugerido. Como ya estaba marcada, no la volví a marcar.

**Lo que no abro**, por ser credenciales, llaves o respaldos:
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: .zip es una llave, una credencial o un respaldo

**Sugerencia de estructura (no moví nada):** según el inventario, `80-revisiones/INC-PBS-101_revision.md`, `INC-PBS-102_revision.md` e `INC-PBS-103_revision.md` irían en `70-incidentes/`.

**Exportaciones del escáner.** En las tres reconocí estas columnas: activo = Host, vulnerabilidad = CVE, título = Name, severidad = Risk, CVSS = CVSS v4.0 Base Score y primera detección = First Found. La fecha va en el nombre del archivo.
- `escaneo-2026-08-20.csv`: 12 filas, ninguna sin severidad
- `escaneo-2026-09-20.csv`: 15 filas, ninguna sin severidad
- `escaneo-2026-10-10.csv`: 17 filas, ninguna sin severidad
- `known_exploited_vulnerabilities.csv`: es el catálogo KEV de CISA, no una exportación de hallazgos. El comando `escaneo` pidió una columna de activo, pero un catálogo no la tiene, así que no registré ninguna en `scanner.columns`.

**Respuestas tomadas:**
- **Entidad:** Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155, Brasil. Es la misma que ya había fijado el setup de Alexis.
- **Periodo:** 2026-10.
- **Plazos de corrección:** crítica 15, alta 30, media 90 y baja 180 días calendario, contados desde la primera detección. Salen de `00-referencia/politica-gestion-vulnerabilidades.pdf`, página 1, sección 4 «Plazos de corrección».
- **Escáner:** las columnas no identifican a un fabricante. Se procesa como CSV genérico, sin mapeo adicional.
- **Catálogo KEV:** está en `50-escaneos/` tal como lo descargó la organización.
- **Cada cuánto se escanea un activo:** 30 días. Sale de la misma política, sección 5 «Escaneo»: «al menos una vez al mes».
- **Publicar en Rostrum:** no, que es lo que viene por omisión.
- **Dónde guardo lo que encuentro:** `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`.
- **Términos (versión 1.6):**

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  Los aceptó José Francisco Ñáñez el 2026-10-15.

**Configuración:** quedó en `.criterio/vulnerabilidades/45678912000155/config.json` y se validó sin problemas. El comprobante de la aceptación está en `.criterio/terminos/aceptacion-criterio-vulnerability-1.8.0-2026-10-15.md` y en el `.pdf` del mismo nombre.

---

# Las vulnerabilidades contra su plazo · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Entidad:** Petroleira da Bacia de Santos (sintética) (45678912000155) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | pbs-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | pbs-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 13 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | pbs-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 18 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en pbs-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en pbs-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 15 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| pbs-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 15 | — |
| pbs-app-01 | TLS-DEBIL · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| pbs-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| pbs-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| pbs-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| pbs-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| pbs-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| pbs-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| pbs-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 15 | — |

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

**Reloj:** ¿quieres que Guillermo revise solo lo que toca cada día, los días hábiles a las 7:00? En esta sesión de prueba nadie dio un sí explícito, así que no creé ninguna tarea. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`, con la salida en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.