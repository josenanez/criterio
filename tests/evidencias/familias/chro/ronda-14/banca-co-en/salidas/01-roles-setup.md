# /criterio-roles:roles-setup talento/901555123-banco-cordillera-sintetico

Norma is set up for Banco Cordillera Sintético (901555123), and the first profile-check report is written. The terms are accepted, the folder is marked and the run is logged.

Nobody was available to answer questions, so I took each answer from the documents:

- **Standard:** CUOC, from the file in `00-referencia/`. I confirmed it processes by looking up occupation 24111.
- **Education levels:** Bachiller = ISCED 3, Tecnólogo = 5, Profesional = 6, taken from the profiles.
- **Review cycle:** every 12 months, from the selection policy.
- **Pay gap tolerated:** 30 %, from the compensation policy.
- **Prohibited requirements:** age, sex, marital status, photograph, from the selection policy.
- **Report language:** English.
- **Terms:** version 1.6, recorded in the name of José Francisco Ñáñez on 2026-11-16, with receipts in `.criterio/terminos/` as Markdown and PDF.
- **Folder mark:** `_CRITERIO_TALENTO.txt` is in the entity folder.

I processed the 7 profiles. The engine found 16 signals, and the profile-check report shows 9 of them:

- **Education level:** PC-03 asks for more than its occupation requires, and PC-07 asks for less.
- **Occupation code:** PC-05's code 42999 is not in the CUOC, and PC-06 has no code.
- **Review overdue:** PC-01 was due on 2026-03-01 (260 days).
- **Missing from the profile:** PC-01 leaves out «Legislación tributaria» and PC-04 leaves out «Análisis de necesidades», with no reason given.
- **No task behind them:** PC-02 R5 «Hombre menor de 35 años» and PC-07 R4 «Dominio del inglés de negocios».

The other 7 signals belong to commands I did not run: 4 prohibited requirements, 1 profile overlap, 1 salary outside its band and 1 unexplained pay gap.

I set no daily clock, because a scheduled task needs an explicit yes. To run it by hand, use `/criterio-roles:roles-wake`. The two `foto.jpg` files in `30-candidatos/` are a format Norma doesn't process, so I left them alone.

Files are in `estado-talento/901555123-banco-cordillera-sintetico/`, except the config:
- `perfiles/2026-11/reporte-profile-check.md`
- `corridas/salida-roles-setup.md`
- `.criterio/perfiles/901555123/config.json` (the configuration)