# /criterio-vulnerability:vuln-sla 

Términos vigentes (versión 1.6, ya aceptados). Hay tres vulnerabilidades pasadas de plazo y una excepción vencida.

# Las vulnerabilidades contra su plazo · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | ogl-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | ogl-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Abierta después del plazo, sin excepción vigente (`vuln_past_sla`) | ogl-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 4 | Excepción vencida y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en ogl-db-01: la excepción venció el 2026-09-30 | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |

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

- `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`: excluidos por omisión, porque son credenciales, llaves o respaldos.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

`50-escaneos/escaneo-2026-10-10.csv` · `60-remediacion/excepciones.csv` · F-05 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-vuln-sla-1`, con 9 hallazgos. La salida completa está en `corridas/salida-vuln-sla.md`.

Dos notas sobre cómo corrió:
- Las comillas del reporte de arriba están resumidas en algunas columnas (quité las columnas vacías "Monto"). El archivo guardado lleva el reporte completo del motor.
- La fecha del sistema es 2026-12-02. Todo se calculó con `--today 2026-10-15`, como pediste.