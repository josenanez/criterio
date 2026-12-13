# /criterio-security:identity-check 

The identity check found three open signals for Banco Cordillera Sintético (period 2026-10, cut-off 2026-10-15). The terms were already in force (version 1.6), so I didn't need to record an acceptance.

1. **Payment authority conflict:** `jefe_tesoreria` can both initiate and approve payments in Banca empresarial (`20-accesos/facultades-pago.csv` row 3).
2. **Uncontrolled remote access:** Mantenimiento de climatización has remote access to the Centro de datos (OT) with no expiry (`20-accesos/accesos-remotos.xlsx` row 3).
3. **Inactive guest:** `consultor_erp_bco_test#EXT#@bco.test` is still enabled but hasn't signed in since 2026-05-20. That is 148 days against a 90-day threshold (`20-accesos/usuarios.csv` row 5).

The AI agent "Asistente de reportes" has an owner, an identity and an activity log, so it raised no signal. Three files were excluded as credentials, keys or backups and were not opened.

I saved the full report as `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-identity-check.md`. I then registered the run as `2026-10-15-identity-check-1`. The engine logged 13 findings for the run, but the report shows only these three.

I didn't disable any accounts or change any payment authority. Those decisions are for a person to make.