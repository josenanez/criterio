# /criterio-vulnerability:vuln-sla 

Tres vulnerabilidades abiertas pasan el plazo de la política sin excepción vigente. Una excepción venció y su vulnerabilidad sigue abierta. Los términos 1.6 ya estaban aceptados con la versión 1.6.0, así que no hubo que registrar nada. Usé `--today 2026-10-15` en cada llamada que lo acepta.

# Las vulnerabilidades contra su plazo · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.6.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días de atraso | Cita |
|---|---|---|---|---|---|
| 1 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | bcn-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días); la política da 60 | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | bcn-web-01 · CVE-2099-12001 · Ejecución remota en el portal: crítica, abierta desde el 2026-08-20 (56 días); la política da 15 | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | bcn-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: crítica, abierta desde el 2026-09-20 (25 días); la política da 15 | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Excepción vencida y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en bcn-db-01: la excepción venció el 2026-09-30 | Gerente de tecnología | 15 | `60-remediacion/excepciones.xlsx` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

## El resultado

**Plazos de la política:** crítica 15 días · alta 30 días · media 60 días · baja 120 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| bcn-ad-01 | CVE-2099-12006 · Delegación insegura en el directorio | crítica | 2026-09-20 | 25 | 15 | — |
| bcn-app-01 | 40001 · Suites de cifrado débiles | baja | 2026-02-01 | 256 | 120 | 2026-12-31 |
| bcn-backup-01 | CVE-2099-12004 · Servicio de respaldo expuesto | media | 2026-09-20 | 25 | 60 | — |
| bcn-correo-01 | CVE-2099-12005 · Inyección en el servidor de correo | alta | 2026-09-20 | 25 | 30 | — |
| bcn-db-01 | CVE-2099-12003 · Escalamiento en el motor de base de datos | media | 2026-06-01 | 136 | 60 | 2026-09-30 |
| bcn-fw-borde-01 | CVE-2099-12002 · Omisión de autenticación en el cortafuegos | alta | 2026-09-20 | 25 | 30 | — |
| bcn-web-01 | CVE-2099-11001 · Cabecera de seguridad ausente | baja | 2026-10-10 | 5 | 120 | — |
| bcn-web-01 | CVE-2099-11003 · Desbordamiento en el servidor web | media | 2026-10-10 | 5 | 60 | — |
| bcn-web-01 | CVE-2099-12001 · Ejecución remota en el portal | crítica | 2026-08-20 | 56 | 15 | — |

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

La salida quedó en `corridas/salida-vuln-sla.md` y la corrida se registró como `2026-10-15-vuln-sla-1`.

Hice una adaptación: el reporte que el motor guardó en `vulnerabilidades/2026-10/reporte-vuln-sla.md` es la fuente. Aquí lo reproduzco con la columna «Monto» quitada (estaba vacía) y las mayúsculas de «crítica» corregidas. El archivo `corridas/salida-vuln-sla.md` es una copia exacta del reporte del motor, no de esta versión.