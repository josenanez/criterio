# /criterio-vulnerability:vuln-scan 

The scan found 14 signals for Banco Cordillera Sintético, period 2026-10, cut-off 2026-10-10. The terms were already current, accepted for version 2.5.0, so I didn't record them again.

The inventory has 74 files. Three were excluded and never opened: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` and `90-continuidad/respaldo-correo-2026-06-20.zip`. Three review files sit in `80-revisiones/`, where the engine says they would belong in `70-incidentes/`. I didn't ask for any scanner-export review, and the engine asked no questions.

The three scans (2026-08-20, 2026-09-20, 2026-10-10) plus the KEV catalog (3 entries) leave 9 vulnerabilities open in the last scan of each asset. The report is not published in Rostrum.

The signals, grouped:
- **Past deadline:**
  - bco-web-01 CVE-2099-12001 (critical, 41 days late).
  - bco-ad-01 CVE-2099-12006 (critical, 10 days late).
  - bco-db-01 CVE-2099-12003 (medium, 76 days late). Its exception expired on 2026-09-30.
  - Pentest finding PT-01, 45 days late.
- **KEV:**
  - bco-fw-borde-01 CVE-2099-12002 is 14 days past its 2026-10-01 due date, with known ransomware use.
  - It is also marked mitigated with no evidence of the mitigation.
- **Closed without a confirming rescan:**
  - TK-203 (bco-correo-01): the 2026-10-10 scan still finds it.
  - TK-202 (bco-backup-01): no later scan includes the asset.
  - PT-02: no retest confirms the closure.
- **End of support:** bco-correo-01 has had no vendor support since 2025-10-14.
- **Coverage:**
  - bco-prueba-07 is on the network but not in the inventory.
  - bco-vpn-01 and bco-ws-finanzas-01 are in the inventory but no scan in the last 30 days includes them.

The run is registered as `2026-10-15-vuln-scan-1`. The full report is in `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-vuln-scan.md`, and the engine also writes it under `vulnerabilidades/2026-10/reporte-vuln-scan.md`.