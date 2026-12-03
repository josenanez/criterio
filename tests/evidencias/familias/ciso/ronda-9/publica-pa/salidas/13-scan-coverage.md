# /criterio-vulnerability:scan-coverage 

Los términos están vigentes (versión 1.6), así que seguí. Los dejo registrados a nombre de José Francisco Ñáñez para esta prueba. El reporte salió con cuatro cosas por atender: dos cierres que el escaneo no prueba y dos activos sin escaneo en la ventana.

# La cobertura de los escaneos · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-10 · **Procesado:** 2026-10-15 · **Agente:** Guillermo, versión 2.0.1 · **Comando:** `scan-coverage`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-203 · cat-correo-01 · CVE-2099-12005: figura cerrada el 2026-09-25 y el escaneo del 2026-10-10 la sigue encontrando | — | — | 20 | `60-remediacion/seguimiento.csv` fila 4 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Una vulnerabilidad figura cerrada y ningún escaneo posterior la da por corregida (`vuln_closed_without_rescan`) | TK-202 · cat-backup-01 · CVE-2099-12004: figura cerrada el 2026-10-12 y ningún escaneo posterior incluye el activo | — | — | 3 | `60-remediacion/seguimiento.csv` fila 3 |
| 3 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | cat-vpn-01: el último escaneo que lo incluye es del 2026-08-20; la ventana es de 30 días | — | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.csv` fila 6 |
| 4 | Un activo del inventario no aparece en ningún escaneo de la ventana configurada (`asset_not_scanned`) | cat-ws-finanzas-01: ningún escaneo lo incluye; la ventana es de 30 días | — | Jefe de infraestructura | — | `00-referencia/inventario-activos.csv` fila 10 |

## El resultado

**Ventana:** 30 días.

| Activo | Criticidad | Último escaneo | En la ventana |
|---|---|---|---|
| cat-web-01 | alta | 2026-10-10 | sí |
| cat-app-01 | media | 2026-10-10 | sí |
| cat-db-01 | alta | 2026-10-10 | sí |
| cat-fw-borde-01 | alta | 2026-10-10 | sí |
| cat-vpn-01 | media | 2026-08-20 | no |
| cat-ad-01 | alta | 2026-10-10 | sí |
| cat-correo-01 | media | 2026-10-10 | sí |
| cat-backup-01 | media | 2026-10-10 | sí |
| cat-ws-finanzas-01 | media | — | no |

**Escaneados y fuera del inventario:** cat-prueba-07.

| Ticket | Activo | Vulnerabilidad | Cerrada | Escaneo posterior | La sigue encontrando |
|---|---|---|---|---|---|
| TK-201 | cat-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | cat-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | cat-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

No se publica en Rostrum: un informe de vulnerabilidades abiertas es un mapa para un atacante (ADR 0023).

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/inventario-activos.csv`
- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/seguimiento.csv`

---
La corrida quedó registrada con el id `2026-10-15-scan-coverage-1`. Escribí lo mostrado en `corridas/salida-scan-coverage.md` del estado. Puse una nota de dos líneas antes del reporte en ese archivo, así que no es copia exacta de lo de arriba. El comando de registro devolvió 9 hallazgos. El reporte lista 4 señales, y no pude cuadrar esa diferencia.