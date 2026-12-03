# /criterio-vulnerability:vuln-sla 

Términos vigentes (versión 1.6). Esta fue una corrida de prueba sin interfaz con fecha 2026-10-15, y no hubo preguntas que responder.

# Las vulnerabilidades contra su plazo · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | cat-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días); la política da 60 | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | cat-web-01 · CVE-2099-12001 · Ejecución remota en el portal: crítica, abierta desde el 2026-08-20 (56 días); la política da 10 | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | cat-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: crítica, abierta desde el 2026-09-20 (25 días); la política da 10 | — | 15 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Excepción vencida y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en cat-db-01: la excepción venció el 2026-09-30 | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** crítica 10 días · alta 30 días · media 60 días · baja 120 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| cat-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | crítica | 2026-09-20 | 25 | 10 | — |
| cat-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 120 | 2026-12-31 |
| cat-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 60 | — |
| cat-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| cat-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 60 | 2026-09-30 |
| cat-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| cat-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 120 | — |
| cat-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 60 | — |
| cat-web-01 | CVE-2099-12001 · Ejecución remota en el portal | crítica | 2026-08-20 | 56 | 10 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.xlsx`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

Dos aclaraciones sobre esta corrida:

- **Aceptación de términos:** no hizo falta registrarla, porque `terminos` ya devolvió `vigente: true` (versión 1.6, aceptada con la 2.0.1). No se volvió a escribir ningún comprobante a nombre de José Francisco Ñáñez.
- **Corrida registrada:** la salida quedó en `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/corridas/salida-vuln-sla.md`. El motor la registró como `2026-10-15-vuln-sla-1`, con 9 hallazgos.