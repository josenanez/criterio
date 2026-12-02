# /criterio-vulnerability:vuln-setup seguridad/766123458-minera-del-desierto-de-atacama-sintetica

Soy Guillermo. Pongo cada vulnerabilidad del escáner al lado del plazo para corregirla; no corro escaneos ni apruebo excepciones.

Guillermo ya está listo sobre Minera del Desierto de Atacama (sintética). Esta entidad ya tenía una configuración de vulnerabilidades de una corrida anterior, y la confirmé contra los documentos. No cambió nada: solo quedó registrada de nuevo la aceptación de los términos.

**Carpeta:** 1. `seguridad/766123458-minera-del-desierto-de-atacama-sintetica`. Ya está marcada con `_CRITERIO_SEGURIDAD.txt` y tiene las carpetas de `00-` a `90-`. Es la única candidata, así que la tomo.

**Lo que no abro:**
- `00-referencia/credenciales-vpn.txt`: por su nombre, es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

Las tres revisiones de `80-revisiones/` irían en `70-incidentes/` según la estructura. Lo dejo como sugerencia y no muevo nada.

**Exportaciones:** procesé las tres de `50-escaneos/` (2026-08-20, 2026-09-20 y 2026-10-10). Todas son de Tenable y no les falta ninguna columna. `known_exploited_vulnerabilities.csv` es el catálogo KEV de CISA, no una exportación del escáner. Por eso no trae columna de activo y no registré ninguna en `scanner.columns`.

**Respuestas tomadas de los documentos, en una línea cada una:**
- **Entidad:** Minera del Desierto de Atacama (sintética), 766123458, CL. **Periodo:** 2026-10.
- **Plazos:** crítica 15, alta 30, media 90 y baja 180 días calendario, contados desde la primera detección. Salen de la sección 4 de la política.
- **Escáner:** Tenable Vulnerability Management. **Catálogo KEV:** sí está. **Cada cuánto se escanea un activo:** 30 días, por la sección 5 de la política («al menos una vez al mes»).
- **Publicar en Rostrum:** no. **Dónde guardo lo que encuentro:** `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica`.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-vulnerability-1.8.0-2026-10-15-2.md` y en su `.pdf`.

---

# Las vulnerabilidades contra su plazo · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en mdc-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en mdc-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| mdc-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 15 | — |
| mdc-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| mdc-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| mdc-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| mdc-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| mdc-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| mdc-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| mdc-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| mdc-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 15 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: única candidata, ya marcada con _CRITERIO_SEGURIDAD.txt; sesión de prueba sin interfaz)
- ¿Entidad, identificación fiscal y país? → Minera del Desierto de Atacama (sintética), 766123458, CL (sugerida: la misma del setup de Alexis)
- ¿Periodo? → 2026-10 (sugerida desde la fecha de la prueba)
- ¿Plazos de corrección por severidad? → Crítica 15, alta 30, media 90, baja 180 días calendario, contados desde la primera detección (sugerida desde la política)
- ¿De qué escáner salen las exportaciones? → Tenable Vulnerability Management: el motor reconoció asset.name, definition.cve, definition.name, severity, definition.cvss4.base_score, first_observed y last_seen en las tres exportaciones; sin mapeo en scanner.columns (sugerida)
- ¿El catálogo KEV de CISA está en 50-escaneos/? → Sí: known_exploited_vulnerabilities.csv; es el catálogo, no una exportación del escáner, por eso no trae columna de activo (sugerida)
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → 30 días: la política dice «al menos una vez al mes» (sugerida)
- ¿Se publican los reportes en Rostrum? → No (por omisión: un informe de vulnerabilidades abiertas es un mapa para un atacante)
- ¿Dónde guardo lo que encuentro? → estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: el mismo estado de la familia)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → No se preguntó: la carpeta ya estaba marcada
- ¿Programo la tarea diaria (reloj)? → No: sesión de prueba sin interfaz, sin sí explícito

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito para programarlo. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.

El motor también encontró señales que este reporte no muestra: una vulnerabilidad KEV vencida, dos cierres sin un escaneo posterior que los pruebe y dos activos sin escanear. Las muestran `/criterio-vulnerability:kev-check` y `/criterio-vulnerability:scan-coverage`. La corrida quedó registrada como `2026-10-15-vuln-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.