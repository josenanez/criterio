# /criterio-resilience:resilience-setup seguridad/901555123-banco-cordillera-sintetico

Amparo is set up for Banco Cordillera Sintético. The incident-timeline report ran and found three signals. I did not run `notifications` or `continuity-tests`; those are the next commands.

No one was available to answer, so every answer came from the documents:
- **Entity:** Banco Cordillera Sintético, 901555123, CO, period 2026-10, report in English.
- **Policy deadlines (response policy v2):** containment is 4 h for critical, 24 h for high, 72 h for medium and 168 h for low. The post-incident review is due within 10 calendar days of closing.
- **Matrix and calendar:** both were recognized without any column mapping.
- **Terms:** v1.6 recorded as accepted by José Francisco Ñáñez on 2026-10-15. The receipt is in `.criterio/terminos/`, as Markdown and PDF.
- **Folder marker:** not created, because no one could confirm it.
- **Clock:** not scheduled, for the same reason. Run `/criterio-resilience:resilience-wake` by hand.

**Not opened (excluded):** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` and `90-continuidad/respaldo-correo-2026-06-20.zip`. The first is a credential by name, the second a key, the third a backup.

**Out of place:** the three files in `80-revisiones/` belong in `70-incidentes/` by the structure. I moved nothing.

I carried 6 incidents with their notifications, 3 post-incident reviews and 4 continuity tests into the period record. The reviews and tests had no signals in this run.

**Signals:**
1. INC-BCO-102 (high) was contained in 30 hours; the policy allows 24.
2. INC-BCO-106 (high) was detected on 2026-09-28 at 16:45 with no containment recorded; the policy allows 24 hours.
3. INC-BCO-105 closed on 2026-08-25 with no post-incident review; the policy allows 10 days.

**Open for a person:**
- **INC-BCO-103:** the scope of the stolen data is still being determined, so I left it empty. No crisis committee decision on the 2026-10-19 publication threat is in the folder.
- **INC-BCO-106:** the report says containment is pending, so I left the containment time empty.

Files are in `estado-seguridad/901555123-banco-cordillera-sintetico`:
- `resiliencia/2026-10/ficha.json`
- `resiliencia/2026-10/reporte-incident-timeline.md`
- `corridas/salida-resilience-setup.md`

The config is `.criterio/resiliencia/901555123/config.json`. The run is registered as `2026-10-15-resilience-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that's how others who need it find it.