# /criterio-vulnerability:vuln-scan 

The scan found 14 signals for period 2026-10, and 9 vulnerabilities are open in the last scan of each asset. The terms were already current (accepted for version 2.5.0), so I didn't record a new acceptance. The 2026-10-10 export's columns were recognized, so I asked no questions. I passed `--today 2026-10-15` to every call that accepts it, except the `terminos`, `inventario`, `excluidos` and `escaneo` commands, which don't take it.

The report is saved at `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-scan.md`, and the run is registered as `2026-10-15-vuln-scan-1`. The full report is in `corridas/salida-vuln-scan.md`.

Signals by type (14 in all):

| Count | Signal |
|---|---|
| 3 | Open past the policy deadline: bco-db-01, bco-web-01 and bco-ad-01 |
| 2 | Marked closed with no scan showing it fixed |
| 2 | Inventory assets not in any scan within the window: bco-vpn-01 and bco-ws-finanzas-01 |
| 1 | End of support: bco-correo-01 |
| 1 | Penetration finding PT-01 past its deadline |
| 1 | Penetration finding PT-02 closed with no retest |
| 1 | KEV vulnerability past its remediation date: bco-fw-borde-01 |
| 1 | KEV vulnerability on bco-fw-borde-01 marked mitigated without evidence |
| 1 | Expired remediation exception on bco-db-01 |
| 1 | Asset on the network that is not in the inventory: bco-prueba-07 |

The engine excluded three credential, key or backup files and did not open them. It also flagged the three files in `80-revisiones/` as belonging in `70-incidentes/`. That doesn't affect this report.

This report is not published in Rostrum, because it is a map of open vulnerabilities.