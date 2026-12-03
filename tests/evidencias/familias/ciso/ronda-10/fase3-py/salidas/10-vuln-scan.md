# /criterio-vulnerability:vuln-scan 

No llegaron exportaciones nuevas a `50-escaneos/` desde la corrida anterior, y no se abrió ningún archivo excluido (la lista vino vacía). Hay tres archivos en la carpeta equivocada: `50-escaneos/activos-escaneados_2026-08-15.csv` y `50-escaneos/activos-escaneados_2026-09-30.csv` van en `00-referencia/`, y `80-revisiones/INC-2026-41_revision_2026-08-28.pdf` va en `70-incidentes/`.
Falta confirmar si se aplica la regla de la política de que el puntaje CVSS manda sobre la severidad del escáner. Hasta entonces, CVE-2026-21902 se queda en la severidad del escáner (alta) y no se reclasificó a mano.

# Qué cambió en las vulnerabilidades · Banco de Paraguay (sintetizado) · periodo 2026-09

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

- ¿Cuáles son los plazos de corrección por severidad? → Los de la política POL-SEC-01, sección 1, en días calendario desde la primera detección: crítica 15, alta 30, media 60, baja 90. Fuente: 00-referencia/politicas-seguridad_2026-09-30.docx, sección 1.
- ¿Qué severidad manda cuando el escáner y el puntaje CVSS no coinciden? → La política dice que manda el puntaje CVSS v3.1 (sección 1, «Si difiere de la severidad del escáner, prevalece CVSS»). El motor toma la severidad del escáner cuando la exportación la trae y no tiene cómo aplicar esa regla: en escaneo_2026-09-30.csv hay filas cuya severidad del escáner no coincide con su CVSS (p. ej. CVE-2026-21902, «Alta» con 9.8). Queda pendiente de confirmar con la persona; no se reclasificó a mano.
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → El trimestre, según la persona: 92 días, el valor que el motor da a «trimestral».

## Fuentes

- `50-escaneos/escaneo_2026-09-30.csv`
- Fuentes técnicas: F-05 (families/criterio-ciso/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-vuln-scan-1`. La salida está guardada en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-vuln-scan.md`.