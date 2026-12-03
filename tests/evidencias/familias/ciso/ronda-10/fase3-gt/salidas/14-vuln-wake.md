# /criterio-vulnerability:vuln-wake 

Hoy tocaba `vuln-scan` por la revisión semanal; no había documentos nuevos. Los términos están vigentes, nadie dejó peticiones y ningún archivo quedó excluido.

Tres archivos están en una carpeta que no les corresponde:
- Los dos listados de activos escaneados que están en `50-escaneos/` van en `00-referencia/`.
- La revisión de INC-2026-21 que está en `80-revisiones/` va en `70-incidentes/`.

---

# Qué cambió en las vulnerabilidades · Banco de Guatemala (sintetizado) · periodo 2026-09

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

- ¿Cuáles son los plazos de corrección por severidad? → Los de POL-SEC-01, sección 1 de 00-referencia/politicas-seguridad_2026-09-30.docx: crítica 15, alta 30, media 60 y baja 90 días calendario desde la primera detección. Confirmados en el setup.
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → La persona respondió «el trimestre»; se registró como 90 días en thresholds.scan_window_days. La política no lo dice.
- ¿Se publican los reportes de Guillermo en Rostrum? → Sí, por decisión de la persona en el setup (vulnerability.publish: true).
- La política dice que, si difieren, prevalece el CVSS v3.1 sobre la severidad del escáner. ¿Cómo se clasifica CVE-2026-21902 en core-db-01, que el escáner marca Alta con CVSS 9.8? → Por POL-SEC-01, sección 1, le corresponde Crítica (15 días). El motor de esta versión aplica la severidad del escáner cuando la trae, así que el cálculo de este periodo la trata como Alta (30 días). Queda pendiente de corregir en el motor; no se forzó con un mapeo de columnas porque hacerlo deja sin severidad a todas las filas.

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso 2026-09: `2026-10-15-vuln-scan-2` y `2026-10-15-vuln-wake-1`.