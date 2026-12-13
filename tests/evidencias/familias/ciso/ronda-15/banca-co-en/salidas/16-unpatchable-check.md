# /criterio-vulnerability:unpatchable-check 

The terms are in force, and the engine ran for period 2026-10 with `--today 2026-10-15`. Two signals need attention.

# What will not get a patch · Banco Cordillera Sintético · period 2026-10

**Entity:** Banco Cordillera Sintético (901555123) · **Cut-off date:** 2026-10-10 · **Processed:** 2026-10-15 · **Agent:** Guillermo, version 2.5.0 · **Command:** `unpatchable-check`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | An in-scope asset runs a product whose vendor end of support has passed, per the table with its source (`asset_end_of_life`) | bco-correo-01: Correo Sintético 2016 CU23 without vendor support since 2025-10-14 | — | Jefe de infraestructura | 366 | `00-referencia/inventario-activos.xlsx` row 8 · `00-referencia/fin-de-soporte.csv` row 2 |
| 2 | A KEV vulnerability shows as mitigated with no evidence of the mitigation on that asset (`kev_mitigated_without_evidence`) | bco-fw-borde-01 · CVE-2099-12002: it is in the KEV catalog and shows as mitigated with no evidence of the mitigation on that asset | — | — | — | `60-remediacion/seguimiento.xlsx` row 6 · `50-escaneos/known_exploited_vulnerabilities.csv` row 3 |

## The result

| Asset | Product | Version | End of support | Source |
|---|---|---|---|---|
| bco-db-01 | Base de Datos Sintética | 19c | 2032-04-30 | https://proveedor-sintetico.test/ciclo-de-vida |
| bco-ad-01 | Directorio Sintético | 2022 | 2031-10-14 | https://proveedor-sintetico.test/ciclo-de-vida |
| bco-correo-01 | Correo Sintético | 2016 CU23 | 2025-10-14 | https://proveedor-sintetico.test/ciclo-de-vida |

| Asset | Vulnerability | In the KEV catalog | Mitigation evidence |
|---|---|---|---|
| bco-fw-borde-01 | CVE-2099-12002 | yes | — |
| bco-web-01 | CVE-2099-11003 | yes | 60-remediacion/mitigacion-web-01.pdf |

## What could not be processed

- `00-referencia/credenciales-vpn.txt`: excluded by default: by its name it is a credential or a key
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluded by default: .pem is a key, a credential or a backup
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluded by default: .zip is a key, a credential or a backup

## The questions it asked

None in this run.

## Sources

- `00-referencia/fin-de-soporte.csv`
- `00-referencia/inventario-activos.xlsx`
- `50-escaneos/known_exploited_vulnerabilities.csv`
- `60-remediacion/seguimiento.xlsx`

The run is registered as `2026-10-15-unpatchable-check-1`. The output is saved at `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-unpatchable-check.md`.

The saved file also includes the two-line intro that opens this message, so it differs slightly from what's shown here.