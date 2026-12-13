# /criterio-vulnerability:scan-coverage 

Términos vigentes (versión 1.6, aceptación registrada). Este es el reporte de cobertura del periodo 2026-10, sin preguntas pendientes:

# La cobertura de los escaneos · Banco Cordillera (sintético) · periodo 2026-10

**Entidad:** Banco Cordillera (sintético) (901555123) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.5.0 · **Comando:** `scan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · bco-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 5 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · bco-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 4 |
| 3 | Un escaneo de la ventana encontró en la red un activo que no está en el inventario (`asset_not_in_inventory`) | bco-prueba-07: el escaneo del 2026-09-20 lo encontró en la red y no está en el inventario de activos | — | — | — | `50-escaneos/escaneo-2026-09-20.csv` · `00-referencia/inventario-activos.xlsx` fila 2 |
| 4 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | bco-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` fila 6 |
| 5 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | bco-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` fila 10 |

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| bco-web-01 | alta | 2026-10-10 | sí |
| bco-app-01 | media | 2026-10-10 | sí |
| bco-db-01 | alta | 2026-10-10 | sí |
| bco-fw-borde-01 | alta | 2026-10-10 | sí |
| bco-vpn-01 | media | 2026-08-20 | no |
| bco-ad-01 | alta | 2026-10-10 | sí |
| bco-correo-01 | media | 2026-10-10 | sí |
| bco-backup-01 | media | 2026-10-10 | sí |
| bco-ws-finanzas-01 | media | — | no |

**Escaneados y fuera del inventario:** bco-prueba-07.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | bco-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | bco-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | bco-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/escaneo-2026-09-20.csv`
- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/seguimiento.xlsx`

La corrida quedó registrada como `2026-10-15-scan-coverage-1`. Dos aclaraciones sobre cómo la ejecuté:
- Los términos ya estaban vigentes, así que no registré ninguna aceptación nueva.
- La salida completa está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-scan-coverage.md`.