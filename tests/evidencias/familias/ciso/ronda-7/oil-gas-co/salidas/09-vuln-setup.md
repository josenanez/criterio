# /criterio-vulnerability:vuln-setup seguridad/900555812-operadora-de-campos-del-llano-sintetica

Guillermo ya está configurado para la Operadora de Campos del Llano Sintética (NIT 900555812), y la primera ficha de 2026-10 salió con cuatro asuntos por atender. No quedó ninguna pregunta abierta: los plazos salen de la sección 4 de la política (crítica 15, alta 30, media 90 y baja 180 días) y la ventana de escaneo, de la sección 5 (30 días). Las tres exportaciones son de Tenable Vulnerability Management y el motor reconoció todas sus columnas. `known_exploited_vulnerabilities.csv` es el catálogo KEV, no una exportación, así que no registré ninguna columna para él. Los términos quedaron aceptados a nombre de José Francisco Ñáñez con fecha 2026-10-15. La configuración está en `.criterio/vulnerabilidades/900555812/config.json` y el comprobante, en `.criterio/terminos/aceptacion-criterio-vulnerability-1.8.0-2026-10-15.md` y `.pdf`.

No abrí `credenciales-vpn.txt`, `servidor-web.pem` ni `respaldo-correo-2026-06-20.zip`. La carpeta ya tenía `_CRITERIO_SEGURIDAD.txt`, así que no la volví a marcar.

# Las vulnerabilidades contra su plazo · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ogl-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ogl-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ogl-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en ogl-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en ogl-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| ogl-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 15 | — |
| ogl-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| ogl-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| ogl-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| ogl-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| ogl-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| ogl-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| ogl-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| ogl-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 15 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

El cálculo del motor encontró 9 señales y este reporte muestra 4. Las otras 5 son una por KEV vencido, dos por cierres sin un escaneo que los pruebe y dos por activos sin escanear. Esas se ven con `/criterio-vulnerability:kev-check` y `/criterio-vulnerability:scan-coverage`.

**Cuándo vuelvo:** no dejé tarea programada, porque necesita un sí explícito y en esta prueba no lo hay. Se corre a mano con `/criterio-vulnerability:vuln-wake`.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`, y lo que mostré está en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.