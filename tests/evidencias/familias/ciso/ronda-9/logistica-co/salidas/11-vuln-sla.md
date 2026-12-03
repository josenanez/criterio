# /criterio-vulnerability:vuln-sla 

Tres vulnerabilidades siguen abiertas fuera de plazo sin excepción vigente, y una excepción venció con la vulnerabilidad aún abierta. El motor escribió el reporte.

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no pedí aceptación. No había ninguna pregunta que contestar.

# Las vulnerabilidades contra su plazo · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | olc-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 |
| 2 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | olc-web-01 · CVE-2099-12001 · Ejecución remota en el portal: crítica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 13 |
| 3 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | olc-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: crítica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 18 |
| 4 | Excepción vencida con la vulnerabilidad abierta (`vuln_exception_expired`) | CVE-2099-12003 en olc-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 15 |

## El resultado

**Plazos de la política:** crítica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| olc-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | crítica | 2026-09-20 | 25 | 15 | — |
| olc-app-01 | TLS-DEBIL · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| olc-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 90 | — |
| olc-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| olc-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| olc-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| olc-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 180 | — |
| olc-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 90 | — |
| olc-web-01 | CVE-2099-12001 · Ejecución remota en el portal | crítica | 2026-08-20 | 56 | 15 | — |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo)

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-vuln-sla-1`. La salida completa está en `corridas/salida-vuln-sla.md`.