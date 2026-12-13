# /criterio-vulnerability:vuln-setup seguridad/901555123-banco-cordillera-sintetico

Guillermo is set up for Banco Cordillera Sintético (901555123). The first report for 2026-10 shows 3 vulnerabilities past their deadline and 1 expired exception.

No one was available to answer, so I took each answer from the documents and stated it:

- **Folder:** `seguridad/901555123-banco-cordillera-sintetico`, the only candidate. I did not create the `_CRITERIO_SEGURIDAD.txt` marker.
- **Excluded, not opened:**
  - `credenciales-vpn.txt`
  - `servidor-web.pem`
  - `respaldo-correo-2026-06-20.zip`
- **Deadlines:** the policy PDF, section 4, gives critical 15, high 30, medium 60 and low 120 calendar days. They are in `vulnerability.sla_days`.
- **Scanner:** the three scan exports use Tenable-style columns, and the engine recognized them without any mapping. `known_exploited_vulnerabilities.csv` is a catalog, not a scan export, so I did not process it as one.
- **Other settings:**
  - Scan window of 30 days, from policy section 5 (monthly scanning).
  - Not published in Rostrum.
  - State in `estado-seguridad/901555123-banco-cordillera-sintetico`.
  - Report language set to English.
- **Terms:** version 1.6 accepted by José Francisco Ñáñez on 2026-10-15. The receipts are `.criterio/terminos/aceptacion-criterio-vulnerability-2.5.0-2026-10-15.md` and `.pdf`.
- **Config:** `.criterio/vulnerabilidades/901555123/config.json`.
- **Clock:** no scheduled task, since no one could confirm one. To run it by hand: `/criterio-vulnerability:vuln-wake`.

**First report (2026-10, cut-off 2026-10-10)**

| Asset | Vulnerability | Severity | Days over deadline |
|---|---|---|---|
| bco-web-01 | CVE-2099-12001 | critical | 41 |
| bco-ad-01 | CVE-2099-12006 | critical | 10 |
| bco-db-01 | CVE-2099-12003 | medium | 76 |

The exception for CVE-2099-12003 on bco-db-01 expired on 2026-09-30, and the vulnerability is still open (15 days).

The full report is in `estado-seguridad/901555123-banco-cordillera-sintetico/vulnerabilidades/2026-10/reporte-vuln-sla.md`. The run is logged as `2026-10-15-vuln-setup-1`. `compute` also flagged other signals, such as KEV past due, end-of-life assets and unscanned assets. They are in `resultados.json` and I did not detail them here.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio.