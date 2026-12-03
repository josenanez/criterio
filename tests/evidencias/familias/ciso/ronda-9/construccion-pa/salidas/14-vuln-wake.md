# /criterio-vulnerability:vuln-wake 

Hoy tocaba `vuln-scan`. Los términos ya estaban aceptados (José Francisco Ñáñez, versión 1.6, 2026-10-15) y no había peticiones abiertas en Rostrum. No se publica nada en Rostrum porque la configuración tiene `vulnerability.publish: false`.

Ojo con una inconsistencia del motor: `inventario` y `escaneo` dicen que las tres exportaciones `.json.gz` no se pueden leer, pero `compute` sí las procesó. El reporte de abajo sale de `compute`.

---

# Qué cambió en las vulnerabilidades · Constructora del Istmo Sintética · periodo 2026-10

**Entidad:** Constructora del Istmo Sintética (15577890122017) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cis-db-01 · CVE-2099-12003: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 7 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cis-web-01 · CVE-2099-12001: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 5 |
| 3 | Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección (`kev_past_due`) | cis-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17 con corrección al 2026-10-01, y el escaneo del 2026-10-10 la sigue encontrando · uso conocido en ransomware | — | — | 14 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 6 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |
| 4 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | cis-ad-01 · CVE-2099-12006: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.json.gz` fila 10 |
| 5 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · cis-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 4 · `50-escaneos/escaneo-2026-10-10.json.gz` |
| 6 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en cis-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en cis-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.json.gz` fila 7 |
| 7 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · cis-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 3 |

## El resultado

| Escaneo | Fecha | Activos | Hallazgos |
|---|---|---|---|
| `50-escaneos/escaneo-2026-08-20.json.gz` | 2026-08-20 | 3 | 4 |
| `50-escaneos/escaneo-2026-09-20.json.gz` | 2026-09-20 | 7 | 7 |
| `50-escaneos/escaneo-2026-10-10.json.gz` | 2026-10-10 | 7 | 9 |

**Abiertas en el último escaneo de cada activo:** 9 · **Catálogo KEV:** `50-escaneos/known_exploited_vulnerabilities.csv`, 3 entradas.

**Excluidos por omisión:** 3 archivos —credenciales, llaves o respaldos— que el motor no abre: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem`, `90-continuidad/respaldo-correo-2026-06-20.zip`.

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo
- `50-escaneos/`: las exportaciones de Microsoft Defender listan vulnerabilidades, no los equipos escaneados: la cobertura del inventario no se calcula sin otra exportación que lo diga

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-escaneos/escaneo-2026-10-10.json.gz`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- `60-remediacion/excepciones.csv`
- `60-remediacion/seguimiento.xlsx`
- Fuentes técnicas: F-05, F-06, F-09 (families/criterio-ciso/FUENTES.es.md)

---

Quedaron registradas las corridas `2026-10-15-vuln-scan-1` y `2026-10-15-vuln-wake-1`, las dos con el caso 2026-10.

Además:
- **Archivos fuera de lugar:** `inventario` señaló tres revisiones de incidentes (`INC-CIS-101` a `103`) que están en `80-revisiones/` y deberían ir en `70-incidentes/`.
- **Escaneo sin dato:** `escaneo` falló con un error al revisar `escaneo-2026-10-10.json.gz`, porque solo acepta .csv, .xlsx o PDF. Por eso no se revisaron las columnas de la exportación.