# /criterio-vulnerability:vuln-scan 

Los términos están vigentes. No llegaron exportaciones nuevas ni cambiadas a `50-escaneos/` y no se excluyó ningún archivo. Hay tres archivos fuera de su carpeta: los dos `activos-escaneados_*.csv` irían en `00-referencia/` y una revisión de incidente que está en `80-revisiones/` iría en `70-incidentes/`. No está el catálogo KEV, así que no se pudo revisar qué vulnerabilidades se están explotando.

# Qué cambió en las vulnerabilidades · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.guatemala.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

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

La corrida quedó registrada como `2026-10-15-vuln-scan-1`. Lo que se mostró está guardado en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-vuln-scan.md`. Esta corrida no hizo ninguna pregunta.