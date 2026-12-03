# /criterio-vulnerability:vuln-wake 

Today's run had one entity due, and the job was a `vuln-scan`. This was the weekly review, since no new documents arrived. The terms are in force, nobody left a request in Rostrum, and nothing was excluded.

Three files are in the wrong folder. `50-escaneos/activos-escaneados_2026-08-15.csv` and `50-escaneos/activos-escaneados_2026-09-30.csv` belong in `00-referencia/`, and `80-revisiones/INC-2026-41_revision_2026-08-28.pdf` belongs in `70-incidentes/`. The CISA KEV catalog is also missing from `50-escaneos/`, so actively exploited vulnerabilities couldn't be checked.

# Qué cambió en las vulnerabilidades · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.paraguay.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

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

Both runs are logged under case `2026-10`, as `2026-10-15-vuln-scan-2` and `2026-10-15-vuln-wake-1`. The text shown above is saved in `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/`, in `salida-vuln-scan.md` and `salida-vuln-wake.md`.