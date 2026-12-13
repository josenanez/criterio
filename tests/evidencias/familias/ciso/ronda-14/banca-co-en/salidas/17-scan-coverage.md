# /criterio-vulnerability:scan-coverage 

Terms are current (version 1.6, accepted at setup), 901555123 is the only entity configured, and the report below is the engine's output for period 2026-10.

# Scan coverage · Banco Cordillera Sintético · period 2026-10

**Entity:** Banco Cordillera Sintético (901555123) · **Cut-off date:** 2026-10-10 · **Processed:** 2026-10-15 · **Agent:** Guillermo, version 2.5.0 · **Command:** `scan-coverage`

## What needs attention

| # | Signal | What | Owner | Days | Citation |
|---|---|---|---|---|---|
| 1 | Closed with no later scan showing it fixed (`vuln_closed_without_rescan`) | TK-203 · bco-correo-01 · CVE-2099-12005: marked closed on 2026-09-25, and the scan of 2026-10-10 still finds it | — | 20 | `60-remediacion/seguimiento.xlsx` row 5 · `50-escaneos/escaneo-2026-10-10.csv` |
| 2 | Closed with no later scan showing it fixed (`vuln_closed_without_rescan`) | TK-202 · bco-backup-01 · CVE-2099-12004: marked closed on 2026-10-12, and no later scan includes the asset | — | 3 | `60-remediacion/seguimiento.xlsx` row 4 |
| 3 | Scanned asset not in the inventory (`asset_not_in_inventory`) | bco-prueba-07: the scan of 2026-09-20 found it on the network | — | — | `50-escaneos/escaneo-2026-09-20.csv` · `00-referencia/inventario-activos.xlsx` row 2 |
| 4 | Inventory asset not scanned in the window (`asset_not_scanned`) | bco-vpn-01: last scan 2026-08-20; the window is 30 days | Jefe de infraestructura | 56 | `00-referencia/inventario-activos.xlsx` row 6 |
| 5 | Inventory asset not scanned in the window (`asset_not_scanned`) | bco-ws-finanzas-01: no scan includes it; the window is 30 days | Jefe de infraestructura | — | `00-referencia/inventario-activos.xlsx` row 10 |

## The result

**Window:** 30 days.

| Asset | Criticality | Last scan | In the window |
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

**Scanned and outside the inventory:** bco-prueba-07.

| Ticket | Asset | Vulnerability | Closed | Later scan | Still finds it |
|---|---|---|---|---|---|
| TK-201 | bco-app-01 | CVE-2099-11002 | 2026-09-01 | 2026-09-20 | no |
| TK-202 | bco-backup-01 | CVE-2099-12004 | 2026-10-12 | — | no |
| TK-203 | bco-correo-01 | CVE-2099-12005 | 2026-09-25 | 2026-10-10 | 2026-10-10 |

Not published in Rostrum: a report of open vulnerabilities is a map for an attacker (ADR 0023).

## What could not be processed

- `00-referencia/credenciales-vpn.txt`: excluded by default (its name marks it as a credential or key)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluded by default (.pem is a key or credential)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluded by default (.zip may be a backup)

## The questions it asked

None in this run.

## Sources

- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/escaneo-2026-09-20.csv`
- `50-escaneos/escaneo-2026-10-10.csv`
- `60-remediacion/seguimiento.xlsx`

The run is registered as `2026-10-15-scan-coverage-1`.

I dropped the empty "Amount" column from the signals table. The output is saved at `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-scan-coverage.md`.