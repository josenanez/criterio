# /criterio-resilience:resilience-scan 

The scan found 13 signals for Banco Cordillera Sintético (period 2026-10, cut-off 2026-10-15). The terms were already current under version 2.5.0, so I didn't record a new acceptance.

6 incidents, 3 post-incident reviews and 4 tests are now in the period record. The engine accepted them, so there were no `record_issues`. The engine's inventory flagged the three review files as misplaced, since it expects them in `70-incidentes/`. They were processed anyway.

The engine did not open three files, because it excludes credentials, keys and backups by default:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

The signals that matter most:
- **INC-BCO-103** has five signals. Data theft was detected on 2026-09-22 and its scope (categories and volume) is still undetermined. The Superintendencia notification was 6 hours late. A publication threat dated 2026-10-19 has no crisis committee decision on record. The first evidence of the intrusion is from 2026-07-08, which is 76 days before detection against a 30-day threshold. The Portal de clientes was restricted with no continuity plan in the calendar.
- **Late or missing containment:** INC-BCO-102 was contained in 30 hours against a 24-hour limit. INC-BCO-106 has no containment recorded.
- **Missing customer notification:** INC-BCO-104 has no record of the notification the matrix requires within 72 hours.
- **Missing review:** INC-BCO-105 was closed on 2026-08-25 and has no post-incident review within its 10-day limit.
- **Backup gap:** the Core system went 72 hours without a successful backup against a 24-hour RPO.
- **Overdue tests:** the alternate data center recovery test, the corporate email restore test and the customer database restore test, which has never been run.

The full report is `estado-seguridad/901555123-banco-cordillera-sintetico/resiliencia/2026-10/reporte-resilience-scan.md`. The text shown to you is saved in `corridas/salida-resilience-scan.md`, and the run is registered as `2026-10-15-resilience-scan-1`.

I notified no one and ran no tests or restorations. Whoever owns the response decides who notifies and what happens next.