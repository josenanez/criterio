# /criterio-vulnerability:vuln-sla 

Los términos ya estaban vigentes (aceptados en la versión 2.1.0), así que no hizo falta registrar la aceptación de José Francisco Ñáñez. Lo dejé anotado en la salida de la corrida.

# Las vulnerabilidades contra su plazo · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-sla`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.paraguay.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

**Plazos de la política:** critica 15 días · alta 30 días · media 60 días · baja 90 días

| Activo | Vulnerabilidad | Severidad | Abierta desde | Días | Plazo | Excepción hasta |
|---|---|---|---|---|---|---|
| api-gw-01.paraguay.bank.local | CVE-2025-44110 | alta | 2026-07-20 | 87 | 30 | 2026-10-30 |
| core-db-01.paraguay.bank.local | CVE-2026-21902 | alta | 2026-08-15 | 61 | 30 | — |

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

**Dos cosas que el reporte dice y conviene saber:**
- El reporte dice "Se publica en Rostrum porque la configuración lo dice". Yo no publiqué nada.
- Con este informe no puedo revisar lo explotado, porque falta el catálogo KEV.

La corrida quedó registrada como `2026-10-15-vuln-sla-1`, con 1 hallazgo.