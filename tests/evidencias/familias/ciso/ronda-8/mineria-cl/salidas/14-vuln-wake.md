# /criterio-vulnerability:vuln-wake 

El reloj despertó a Guillermo para la entidad 766123458. Los términos están vigentes y no hay peticiones abiertas. Hoy solo tocaba `vuln-scan`, que se corrió completo; abajo va su reporte.

No hay exportaciones nuevas ni cambiadas desde la corrida anterior. Los archivos excluidos (credenciales, llave y respaldo) no se abrieron. Lo más urgente es la vulnerabilidad KEV vencida en el firewall de borde. Tres revisiones de incidentes están en `80-revisiones/`, y según el inventario irían en `70-incidentes/`; ordenarlas le corresponde a Amparo, no a Guillermo.

# Qué cambió en las vulnerabilidades · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `vuln-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-db-01 · CVE-2099-12003 · Escalamiento en el motor de base de datos: media, abierta desde el 2026-06-01 (136 días) y la política da 90 días | — | — | 46 | `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 2 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-web-01 · CVE-2099-12001 · Ejecución remota en el portal: critica, abierta desde el 2026-08-20 (56 días) y la política da 15 días | — | — | 41 | `50-escaneos/escaneo-2026-10-10.csv` fila 14 |
| 3 | Una vulnerabilidad del catálogo KEV sigue abierta después de su fecha de corrección (`kev_past_due`) | mdc-fw-borde-01 · CVE-2099-12002: está en el catálogo KEV desde el 2026-09-17 con corrección al 2026-10-01, y el escaneo del 2026-10-10 la sigue encontrando · uso conocido en ransomware | — | — | 14 | `50-escaneos/escaneo-2026-10-10.csv` fila 15 · `50-escaneos/known_exploited_vulnerabilities.csv` fila 3 |
| 4 | Una vulnerabilidad sigue abierta después del plazo de su severidad en la política, sin una excepción vigente (`vuln_past_sla`) | mdc-ad-01 · CVE-2099-12006 · Delegación insegura en el directorio: critica, abierta desde el 2026-09-20 (25 días) y la política da 15 días | — | — | 10 | `50-escaneos/escaneo-2026-10-10.csv` fila 19 |
| 5 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · mdc-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 4 · `50-escaneos/escaneo-2026-10-10.csv` |
| 6 | Una excepción a la corrección pasó su vencimiento y la vulnerabilidad sigue abierta (`vuln_exception_expired`) | CVE-2099-12003 en mdc-db-01: la excepción venció el 2026-09-30 y la vulnerabilidad sigue abierta en mdc-db-01 | — | Gerente de tecnología | 15 | `60-remediacion/excepciones.csv` fila 3 · `50-escaneos/escaneo-2026-10-10.csv` fila 16 |
| 7 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · mdc-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 3 |
| 8 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | mdc-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` fila 6 |
| 9 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | mdc-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` fila 10 |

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

- ¿Cuál es la carpeta de la entidad? → seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: única candidata, ya marcada con _CRITERIO_SEGURIDAD.txt; sesión de prueba sin interfaz)
- ¿Entidad, identificación fiscal y país? → Minera del Desierto de Atacama (sintética), 766123458, CL (sugerida: la misma del setup de Alexis)
- ¿Periodo? → 2026-10 (sugerida desde la fecha de la prueba)
- ¿Plazos de corrección por severidad? → Crítica 15, alta 30, media 90, baja 180 días calendario, contados desde la primera detección (sugerida desde la política)
- ¿De qué escáner salen las exportaciones? → Tenable Vulnerability Management: el motor reconoció asset.name, definition.cve, definition.name, severity, definition.cvss4.base_score, first_observed y last_seen en las tres exportaciones; sin mapeo en scanner.columns (sugerida)
- ¿El catálogo KEV de CISA está en 50-escaneos/? → Sí: known_exploited_vulnerabilities.csv; es el catálogo, no una exportación del escáner, por eso no trae columna de activo (sugerida)
- ¿Cada cuántos días tiene que escanearse un activo del inventario? → 30 días: la política dice «al menos una vez al mes» (sugerida)
- ¿Se publican los reportes en Rostrum? → No (por omisión: un informe de vulnerabilidades abiertas es un mapa para un atacante)
- ¿Dónde guardo lo que encuentro? → estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica (sugerida: el mismo estado de la familia)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → No se preguntó: la carpeta ya estaba marcada
- ¿Programo la tarea diaria (reloj)? → No: sesión de prueba sin interfaz, sin sí explícito

## Fuentes

- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/escaneo-2026-10-10.csv`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- `60-remediacion/excepciones.csv`
- `60-remediacion/seguimiento.xlsx`
- Fuentes técnicas: F-05, F-06, F-08 (families/criterio-ciso/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso `2026-10`: `vuln-scan` (`2026-10-15-vuln-scan-2`) y `vuln-wake` (`2026-10-15-vuln-wake-1`). Lo que se mostró quedó guardado en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/`.