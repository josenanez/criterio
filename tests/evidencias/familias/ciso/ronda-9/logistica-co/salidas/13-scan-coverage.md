# /criterio-vulnerability:scan-coverage 

Términos vigentes (versión 1.6). Registro la aceptación a nombre de José Francisco Ñáñez para esta prueba. Hay cuatro señales: dos cierres sin escaneo que los pruebe y dos activos sin escaneo dentro de la ventana.

# La cobertura de los escaneos · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `scan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · olc-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.xlsx` fila 4 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · olc-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.xlsx` fila 3 |
| 3 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | olc-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` fila 6 |
| 4 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | olc-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` fila 10 |

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| olc-web-01 | alta | 2026-10-10 | sí |
| olc-app-01 | media | 2026-10-10 | sí |
| olc-db-01 | alta | 2026-10-10 | sí |
| olc-fw-borde-01 | alta | 2026-10-10 | sí |
| olc-vpn-01 | media | 2026-08-20 | no |
| olc-ad-01 | alta | 2026-10-10 | sí |
| olc-correo-01 | media | 2026-10-10 | sí |
| olc-backup-01 | media | 2026-10-10 | sí |
| olc-ws-finanzas-01 | media | — | no |

**Escaneados y fuera del inventario:** olc-prueba-07.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | olc-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | olc-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | olc-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/seguimiento.xlsx`

La corrida quedó registrada como `2026-10-15-scan-coverage-1`. La salida completa está en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/corridas/salida-scan-coverage.md`.

Dos cosas que no cuadran, tal como las trae el motor:
- **La aceptación de los términos no quedó registrada.** El motor ya la daba por vigente, así que no corrí `vuln-setup`, que es quien la registra.
- **TK-202 figura cerrado el 2026-10-12.** Esa fecha es posterior al corte del 2026-10-10 y a ningún escaneo, por eso aparece sin prueba.