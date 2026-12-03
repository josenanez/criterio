# /criterio-vulnerability:vuln-sla 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 2.1.0), así que no registré una aceptación nueva. Corrí el reporte de `vuln-sla` con `--today 2026-10-15`, y la corrida quedó registrada con 1 hallazgo.

# Las vulnerabilidades contra su plazo · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.guatemala.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.guatemala.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.guatemala.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

Se publica en Rostrum porque la configuración lo dice. No publiqué nada, porque este comando no lo hace.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv). Sin él no se revisa lo explotado.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

El reporte está en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/vulnerabilidades/2026-10/reporte-vuln-sla.md`.