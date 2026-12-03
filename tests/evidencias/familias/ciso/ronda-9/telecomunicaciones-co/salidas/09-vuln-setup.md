# /criterio-vulnerability:vuln-setup seguridad/901999123-operador-de-fibra-del-pacifico-sintetico

Guillermo quedó configurado para el Operador de Fibra del Pacífico Sintético (NIT 901999123), periodo 2026-10. El primer reporte encuentra dos vulnerabilidades críticas fuera de plazo y una excepción vencida.

- **Respuestas que tomé por ti, a partir de los documentos:**
  - **Carpeta:** era la única candidata y ya estaba marcada.
  - **Plazos:** crítica 10, alta 30, media 60 y baja 120 días, contados desde la primera detección. Salen del §4 de la política de gestión de vulnerabilidades (versión 3).
  - **Ventana de escaneo:** 30 días, por el §5 de la política («al menos una vez al mes»).
  - **Escáner:** Tenable. Reconoció todas las columnas de las tres exportaciones.
  - **Rostrum:** no se publica nada.
  - **Términos:** los acepté a nombre de José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-vulnerability-2.0.1-2026-10-15.md` y en su `.pdf`.
- **Lo que no abrí:** `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`, por ser credenciales, llaves o respaldos.
- **Lo que no apliqué:** el motor pidió una columna de activo para `known_exploited_vulnerabilities.csv`. No la registré, porque ese archivo es el catálogo KEV de CISA y no una exportación del escáner.
- **Sugerencia, sin cambiar nada:** las tres revisiones de `80-revisiones/` irían en `70-incidentes/`, según el motor.
- **Lo que no muestra este reporte:** el cálculo encontró 9 señales y este reporte solo trae 4. Las otras 5 son 1 KEV vencida, 2 cierres sin un escaneo que los pruebe y 2 activos sin escanear; quedaron en los resultados del cálculo.
- **Configuración:** está en `.criterio/vulnerabilidades/901999123/config.json` y la validación salió sin problemas.

# Las vulnerabilidades contra su plazo · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ofp-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 60 días | — | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ofp-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 10 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | ofp-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 10 días | — | — | 15 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en ofp-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en ofp-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** critica 10 días · alta 30 días · media 60 días · baja 120 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| ofp-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | critica | 2026-09-20 | 25 | 10 | — |
| ofp-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 120 | 2026-12-31 |
| ofp-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 60 | — |
| ofp-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| ofp-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 60 | 2026-09-30 |
| ofp-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| ofp-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 120 | — |
| ofp-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 60 | — |
| ofp-web-01 | CVE-2099-12001 · Ejecución remota en el portal | critica | 2026-08-20 | 56 | 10 | — |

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

**Reloj:** una tarea programada necesita un sí explícito y en esta sesión no hay nadie que lo dé, así que no la creé. Para correrlo a mano: `/criterio-vulnerability:vuln-wake`.
**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-15-vuln-setup-1`, y lo que te mostré está en `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico/corridas/salida-vuln-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.