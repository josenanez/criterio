# /criterio-vulnerability:vuln-scan 

Los términos ya estaban vigentes (aceptados por José Francisco Ñáñez el 2026-10-15). La exportación nueva `escaneo-2026-10-10.csv` se reconoció sin preguntas.

# Qué cambió en las vulnerabilidades · Banco Cordillera Sintético · periodo 2026-10

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un activo en alcance tiene un producto cuyo fin de soporte del fabricante ya pasó, según la tabla con su fuente (`asset_end_of_life`) | bco-correo-01: Correo Sintético 2016 CU23 sin soporte del fabricante desde el 2025-10-14 | — | Jefe de infraestructura | 366 | `00-referencia/inventario-activos.xlsx` fila 8 · `00-referencia/fin-de-soporte.csv` fila 2 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bco-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 60 días | — | — | 76 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 |
| 3 | Un hallazgo de una prueba de penetración sigue abierto después del plazo de su severidad (`pentest_finding_past_sla`) | PT-01 (alta, Prueba externa 2026): reportado el 2026-08-01, sigue abierto y el plazo de la política venció el 2026-08-31 | — | Jefe de infraestructura | 45 | `60-remediacion/pentest.csv` fila 2 |
| 4 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bco-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 13 |
| 5 | Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección (`kev_past_due`) | bco-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17 con corrección al 2026-10-01, y el escaneo del 2026-10-10 la sigue encontrando · uso conocido en ransomware | — | — | 14 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |
| 6 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | bco-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 18 |
| 7 | Una vulnerabilidad del catálogo KEV figura mitigada sin evidencia de la mitigación en ese activo (`kev_mitigated_without_evidence`) | bco-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV y figura mitigada sin evidencia de la mitigación en ese activo | — | — | — | `60-remediacion/seguimiento.xlsx` fila 6 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |
| 8 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · bco-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 5 · `50-escaneos/escaneo-2026-10-10.csv` |
| 9 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en bco-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en bco-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 15 |
| 10 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · bco-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 4 |
| 11 | Un escaneo de la ventana encontró en la red un activo que no está en el inventario (`asset_not_in_inventory`) | bco-prueba-07: el escaneo del 2026-09-20 lo encontró en la red y no está en el inventario de activos | — | — | — | `50-escaneos/escaneo-2026-09-20.csv` · `00-referencia/inventario-activos.xlsx` fila 2 |
| 12 | Un hallazgo de una prueba de penetración se cerró sin una nueva prueba que lo confirme (`pentest_closed_without_retest`) | PT-02: está cerrado y ninguna nueva prueba confirma el cierre | — | Jefe de infraestructura | — | `60-remediacion/pentest.csv` fila 3 |
| 13 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | bco-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` fila 6 |
| 14 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | bco-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` fila 10 |

## El resultado

| Escaneo | Fecha | Activos | Hallazgos |
|---|---|---|---|
| `50-escaneos/escaneo-2026-08-20.csv` | 2026-08-20 | 8 | 4 |
| `50-escaneos/escaneo-2026-09-20.csv` | 2026-09-20 | 8 | 7 |
| `50-escaneos/escaneo-2026-10-10.csv` | 2026-10-10 | 8 | 9 |

**Abiertas en el último escaneo de cada activo:** 9 · **Catálogo KEV:** `50-escaneos/known_exploited_vulnerabilities.csv`, 3 entradas.

**Excluidos por omisión:** 3 archivos —credenciales, llaves o respaldos— que el motor no abre: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem`, `90-continuidad/respaldo-correo-2026-06-20.zip`.

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/fin-de-soporte.csv`
- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/escaneo-2026-09-20.csv`
- `50-escaneos/escaneo-2026-10-10.csv`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- `60-remediacion/excepciones.csv`
- `60-remediacion/pentest.csv`
- `60-remediacion/seguimiento.xlsx`
- Fuentes técnicas: F-05, F-06 (families/criterio-ciso/FUENTES.es.md)