# /criterio-vulnerability:vuln-setup seguridad/901555123-banco-cordillera-sintetico

Guillermo is set up for Banco Cordillera Sintético (901555123, CO), period 2026-10, with the report language set to `en`. The engine accepted the config with no problems, and the first deadline report found 4 signals.

**Setup**
- **Folder:** `seguridad/901555123-banco-cordillera-sintetico` was the only candidate, so I used it.
- **Not opened:** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` and `90-continuidad/respaldo-correo-2026-06-20.zip`. The engine excludes them as credentials, keys or backups.
- **Misplaced files:** the three `80-revisiones/INC-BCO-10x_revision.md` files would belong in `70-incidentes/`. Nothing was moved.
- **Scanner exports:** all three files in `50-escaneos/` have every column recognized (Host, CVE, Name, Risk, CVSS v4.0 Base Score, First Found), so there was no mapping question. The KEV catalog is in the same folder.
- **Deadlines:** the policy gives 15, 30, 60 and 120 calendar days for critical, high, medium and low. These come from section 4 of `00-referencia/politica-gestion-vulnerabilidades.pdf` (policy v3) and are in `vulnerability.sla_days`.
- **Scan window:** 30 days, from section 5 of the same policy ("at least once a month").
- **Publishing:** not published in Rostrum, which is the default.
- **State folder:** `estado-seguridad/901555123-banco-cordillera-sintetico`.
- **Terms:** version 1.6, accepted as José Francisco Ñáñez on 2026-10-15. The receipt is in `.criterio/terminos/` as Markdown and PDF.
- **Mark file:** I did not leave `_CRITERIO_SEGURIDAD.txt` in the folder, because there was no one to authorize it.
- **Scheduled task:** none created. Run `/criterio-vulnerability:vuln-wake` by hand.
- **Scanner product:** left blank, since the documents don't name it.

**First report** (`vuln-sla`, cut-off 2026-10-10, processed 2026-10-15)
- **Past deadline:** `bco-db-01` CVE-2099-12003 (medium, 136 days open against 60), `bco-web-01` CVE-2099-12001 (critical, 56 days against 15) and `bco-ad-01` CVE-2099-12006 (critical, 25 days against 15).
- **Expired exception:** the one on CVE-2099-12003 in `bco-db-01` ran out on 2026-09-30 and the vulnerability is still open. The owner is the Gerente de tecnología.
- **Questions:** the engine asked none.

I wrote this output to `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-vuln-setup.md` and registered the run as `2026-10-15-vuln-setup-1`. The full report is at `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-sla.md`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.