# /criterio-vulnerability:vuln-sla 

Los términos no estaban vigentes (versión 1.6, sin aceptación registrada). Como pediste, registré la aceptación a nombre de José Francisco Ñáñez con fecha 2026-10-15. El comprobante en Markdown y PDF está en `.criterio/terminos/`.

# Las vulnerabilidades contra su plazo · Constructora del Istmo Sintética · periodo 2026-10

**Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Abierta fuera de plazo, sin excepción vigente | cis-db-01 · CVE-2099-12003: media, abierta desde el 2026-06-01 (136 días); la política da 90 | 46 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 7 |
| 2 | Abierta fuera de plazo, sin excepción vigente | cis-web-01 · CVE-2099-12001: crítica, abierta desde el 2026-08-20 (56 días); la política da 15 | 41 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 5 |
| 3 | Abierta fuera de plazo, sin excepción vigente | cis-ad-01 · CVE-2099-12006: crítica, abierta desde el 2026-09-20 (25 días); la política da 15 | 10 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 10 |
| 4 | Excepción vencida y la vulnerabilidad sigue abierta | CVE-2099-12003 en cis-db-01: la excepción venció el 2026-09-30. Responsable: Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.json.gz` fila 7 |

## El resultado

**Plazos de la política:** crítica 15 días · alta 30 días · media 90 días · baja 180 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| cis-ad-01 | CVE-2099-12006 | crítica | 2026-09-20 | 25 | 15 | — |
| cis-app-01 | TLS-DEBIL | baja | 2026-02-01 | 256 | 180 | 2026-12-31 |
| cis-backup-01 | CVE-2099-12004 | media | 2026-09-20 | 25 | 90 | — |
| cis-correo-01 | CVE-2099-12005 | alta | 2026-09-20 | 25 | 30 | — |
| cis-db-01 | CVE-2099-12003 | media | 2026-06-01 | 136 | 90 | 2026-09-30 |
| cis-fw-borde-01 | CVE-2099-12002 | alta | 2026-09-20 | 25 | 30 | — |
| cis-web-01 | CVE-2099-11001 | baja | 2026-10-10 | 5 | 180 | — |
| cis-web-01 | CVE-2099-11003 | media | 2026-10-10 | 5 | 90 | — |
| cis-web-01 | CVE-2099-12001 | crítica | 2026-08-20 | 56 | 15 | — |

El reporte no se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip` quedaron excluidos por omisión. Por su nombre o extensión son credenciales, llaves o respaldos, y no se abren.
- `50-escaneos/`: las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados. La cobertura del inventario no se calcula sin otra exportación que la dé.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.json.gz`
- `60-remediacion/excepciones.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-vuln-sla-1`, con 7 hallazgos. El reporte completo está en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica/vulnerabilidades/2026-10/reporte-vuln-sla.md`. La salida que te mostré quedó en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica/corridas/salida-vuln-sla.md`.