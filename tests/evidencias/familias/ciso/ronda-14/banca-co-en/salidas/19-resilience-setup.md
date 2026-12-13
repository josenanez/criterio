# /criterio-resilience:resilience-setup seguridad/901555123-banco-cordillera-sintetico

Amparo is set up for Banco Cordillera Sintético (901555123), and the first period record (2026-10) is built. The engine found 13 signals. The configuration validated with no problems.

**Folder.** The only candidate was `seguridad/901555123-banco-cordillera-sintetico`, 74 files. The engine did not open three of them:
- `00-referencia/credenciales-vpn.txt` is excluded because its name marks it as a credential.
- `10-controles/A.8.24_certificados/servidor-web.pem` is excluded because .pem is a key.
- `90-continuidad/respaldo-correo-2026-06-20.zip` is excluded because .zip is a backup.

The three files in `80-revisiones/` would sit in `70-incidentes/` under the suggested structure. I moved nothing.

**Answers taken from the documents** (nobody was available to confirm them):
- **Containment hours:** critical 4, high 24, medium 72, low 168, from section 5 of the incident-response policy.
- **Post-incident review:** 10 calendar days after closing, from section 7 of the same policy.
- **Notification matrix and continuity calendar:** columns recognized, nothing to map.
- **Marker file:** I did not leave `_CRITERIO_SEGURIDAD.txt` in your documents.
- **Report language:** English.

**Terms.** I did not display the terms text separately. The full text is in `salida-resilience-setup.md`. Version 1.6 is accepted under José Francisco Ñáñez, 2026-10-15. The receipt is in `.criterio/terminos/` as `aceptacion-criterio-resilience-2.5.0-2026-10-15.md` and `.pdf`.

**Configuration.** It is at `.criterio/resiliencia/901555123/config.json`.

**First record.** I processed 6 incidents, 3 post-incident reviews and 4 continuity tests. The 13 signals are:
- **Incident response:** two incidents were contained late or never contained, and one closed incident has no review.
- **Notifications:** two were late.
- **Continuity tests:** one is overdue, and two restore tests are overdue.
- **Backups:** one system has a gap past its recovery point.
- **Containment:** one case of containing without a continuity plan.
- **Intrusion:** one dwell time over the threshold.
- **Extortion and exfiltration:** one extortion deadline has no decision, and one exfiltration scope is still undetermined.

The incident-timeline report lists three items for attention:
- **INC-BCO-102:** high severity, contained in 30 hours against 24 allowed.
- **INC-BCO-106:** high severity, detected 2026-09-28 with no containment recorded; 24 hours allowed.
- **INC-BCO-105:** closed 2026-08-25 with no review; the policy allows 10 days.

The report is at `estado-seguridad/901555123-banco-cordillera-sintetico/resiliencia/2026-10/reporte-incident-timeline.md`. The run is registered as `2026-10-15-resilience-setup-1`.

**Clock.** I did not create a scheduled task, because that needs an explicit yes. To run it by hand: `/criterio-resilience:resilience-wake`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.