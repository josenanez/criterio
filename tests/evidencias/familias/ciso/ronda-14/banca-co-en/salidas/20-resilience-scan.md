# /criterio-resilience:resilience-scan 

The scan of Banco Cordillera Sintético (901555123) for 2026-10 is done and the run is registered. It found 13 signals.

I didn't extract any new documents. The period's record already held all 6 incidents, 3 post-incident reviews and 4 tests, and `record_issues` came back empty. Terms version 1.6 were already current, so I didn't record a new acceptance.

The 13 signals:
- **INC-BCO-103 (data theft):**
  - The categories and volume of what was taken are still undetermined, 23 days after detection.
  - A publication threat dated 2026-10-19 has no recorded crisis committee decision.
  - The Superintendencia Financiera was notified 6 hours after the 24-hour deadline.
  - The intrusion went 76 days from first evidence to detection, against a 30-day threshold.
  - The Portal de clientes was restricted to contain it and has no continuity plan in the calendar.
- **Other incidents:**
  - INC-BCO-102 was contained in 30 hours, and the policy allows 24.
  - INC-BCO-104 has no record of the customer notification, which the matrix requires within 72 hours.
  - INC-BCO-106 has no containment recorded, and the policy allows 24 hours.
  - INC-BCO-105 has no post-incident review, and the policy allows 10 days.
- **Backup and continuity:**
  - The core system went 72.0 hours without a successful backup, and its RPO is 24 hours.
  - The alternate data center recovery test was due on 2026-08-19.
  - The corporate email restore test was due on 2026-09-18.
  - The client database has no restore test recorded.

Three files were not opened because they are credentials, a key or a backup: `credenciales-vpn.txt`, `servidor-web.pem` and `respaldo-correo-2026-06-20.zip`. The three files in `80-revisiones/` were flagged as belonging in `70-incidentes/`, but I did not move them.

The report is at `estado-seguridad/901555123-banco-cordillera-sintetico/resiliencia/2026-10/reporte-resilience-scan.md`. I saved the output as `corridas/salida-resilience-scan.md`.