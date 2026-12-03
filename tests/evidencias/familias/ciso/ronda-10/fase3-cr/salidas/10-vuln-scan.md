# /criterio-vulnerability:vuln-scan 

Los términos están vigentes: José Francisco Ñáñez los aceptó el 2026-10-15. No hay exportaciones nuevas ni cambiadas desde la corrida anterior, y no se excluyó ningún archivo. El inventario encontró tres archivos en la carpeta equivocada: las dos listas de activos escaneados de `50-escaneos/` deberían estar en `00-referencia/`, y una revisión de incidente de `80-revisiones/` debería estar en `70-incidentes/`.

# Qué cambió en las vulnerabilidades · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.1.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | core-db-01.costa-rica.bank.local · CVE-2026-21902: alta, abierta desde el 2026-08-15 (61 días) y la política da 30 días | — | — | 31 | `50-escaneos/escaneo_2026-09-30.csv` fila 2 |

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

Lo mostrado quedó guardado en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-vuln-scan.md`, y la corrida quedó registrada como `2026-10-15-vuln-scan-1`.