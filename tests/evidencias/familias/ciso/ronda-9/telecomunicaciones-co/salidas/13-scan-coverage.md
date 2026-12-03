# /criterio-vulnerability:scan-coverage 

Términos vigentes (versión 1.6), así que no hizo falta aceptarlos de nuevo. Cobertura calculada con fecha de prueba 2026-10-15.

# La cobertura de los escaneos · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `scan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · ofp-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | 20 | `60-remediacion/seguimiento.csv` fila 4 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · ofp-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | 3 | `60-remediacion/seguimiento.csv` fila 3 |
| 3 | Activo del inventario fuera de la ventana de escaneo (`asset_not_scanned`) | ofp-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.csv` fila 6 |
| 4 | Activo del inventario fuera de la ventana de escaneo (`asset_not_scanned`) | ofp-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | Jefe de infraestructura | — | `00-referencia/inventario-activos.csv` fila 10 |

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| ofp-web-01 | alta | 2026-10-10 | sí |
| ofp-app-01 | media | 2026-10-10 | sí |
| ofp-db-01 | alta | 2026-10-10 | sí |
| ofp-fw-borde-01 | alta | 2026-10-10 | sí |
| ofp-vpn-01 | media | 2026-08-20 | no |
| ofp-ad-01 | alta | 2026-10-10 | sí |
| ofp-correo-01 | media | 2026-10-10 | sí |
| ofp-backup-01 | media | 2026-10-10 | sí |
| ofp-ws-finanzas-01 | media | — | no |

**Escaneados y fuera del inventario:** ofp-prueba-07.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | ofp-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | ofp-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | ofp-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo)

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/inventario-activos.csv`
- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/seguimiento.csv`

La corrida quedó registrada como `2026-10-15-scan-coverage-1`, con 9 hallazgos. La salida mostrada está en `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico/corridas/salida-scan-coverage.md`.