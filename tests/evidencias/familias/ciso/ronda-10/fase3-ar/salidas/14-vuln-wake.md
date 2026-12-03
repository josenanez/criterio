# /criterio-vulnerability:vuln-wake 

Hoy tocaba `vuln-scan`, la revisión semanal. No hay documentos nuevos, cambiados ni borrados, y no se excluyó nada. El inventario marca tres archivos fuera de lugar: `50-escaneos/activos-escaneados_2026-08-15.csv` y `50-escaneos/activos-escaneados_2026-09-30.csv` deberían ir a `00-referencia/`, y `80-revisiones/INC-2026-11_revision_2026-08-28.pdf` debería ir a `70-incidentes/`. En `50-escaneos/` falta el catálogo KEV, y sin él no se revisa qué vulnerabilidades se están explotando.

# Qué cambió en las vulnerabilidades · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.2.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.argentina.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

## El resultado

| Escaneo | Fecha | Activos | Hallazgos |
|---|---|---|---|
| `50-escaneos/escaneo_2026-08-15.csv` | 2026-08-15 | 9 | 3 |
| `50-escaneos/escaneo_2026-09-30.csv` | 2026-09-30 | 8 | 2 |

**Abiertas en el último escaneo de cada activo:** 2 · **Catálogo KEV:** no está.

Se publica en Rostrum porque la configuración lo dice.

## Lo que no se pudo procesar

- `50-escaneos/`: no está el catálogo KEV de CISA (known_exploited_vulnerabilities.csv): sin él no se revisa lo explotado

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso `2026-09`: `2026-10-15-vuln-scan-2` y `2026-10-15-vuln-wake-1`. No había peticiones abiertas, los términos están vigentes y hoy no tocaba otro comando.