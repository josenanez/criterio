# /criterio-vulnerability:scan-coverage 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-15). Este es el reporte de cobertura de los escaneos, con fecha de prueba 2026-10-15. No se publica en Rostrum.

# La cobertura de los escaneos · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 1.8.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · mdc-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 4 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · mdc-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 3 |
| 3 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | mdc-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` fila 6 |
| 4 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | mdc-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` fila 10 |

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| mdc-web-01 | alta | 2026-10-10 | sí |
| mdc-app-01 | media | 2026-10-10 | sí |
| mdc-db-01 | alta | 2026-10-10 | sí |
| mdc-fw-borde-01 | alta | 2026-10-10 | sí |
| mdc-vpn-01 | media | 2026-08-20 | no |
| mdc-ad-01 | alta | 2026-10-10 | sí |
| mdc-correo-01 | media | 2026-10-10 | sí |
| mdc-backup-01 | media | 2026-10-10 | sí |
| mdc-ws-finanzas-01 | media | — | no |

**Escaneados y fuera del inventario:** mdc-prueba-07.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | mdc-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | mdc-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | mdc-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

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
- `60-remediacion/seguimiento.xlsx`

La corrida quedó registrada como `2026-10-15-scan-coverage-1` y el motor contó 9 hallazgos. La salida completa está en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-scan-coverage.md`.