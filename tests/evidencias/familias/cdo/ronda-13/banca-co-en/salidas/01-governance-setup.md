# /criterio-data-governance:governance-setup datos/901555777-banco-cordillera-sintetico

Custodia is set up for Banco Cordillera Sintético (901555777), and the first run found 21 signals. The catalog-check report covers 6 of them.

**What I took from the documents, since nobody could answer**
- **Folder:** `datos/901555777-banco-cordillera-sintetico` was the only candidate, so I used it. All 15 documents were processed.
- **Entity:** Banco Cordillera Sintético, country CO, currency COP.
- **Period:** 2026-11, as you gave it.
- **Tolerance:** 0.5 %, from the data policy.
- **Rostrum:** publishing is on, since the policy doesn't say otherwise.
- **State:** `estado-datos/901555777-banco-cordillera-sintetico`.
- **Language:** English.
- **Terms:** version 1.6, accepted by José Francisco Ñáñez on 2026-11-25. The receipt (Markdown and PDF) is in `.criterio/terminos/`.
- **Marker and clock:** I did not create `_CRITERIO_DATOS.txt` or a scheduled task, because nothing authorized either. By hand, run `/criterio-data-governance:governance-wake`.

**The first ficha**
- It has 3 policies with their review dates, 4 retention periods and 13 report indicators.
- The retention policy doesn't say what its periods count from, so the ficha takes the months as written.

**What the catalog check found**
- **No business owner:** DS-02 Movimientos, DS-12 Pagos a proveedores and DS-13 Campañas de mercadeo.
- **No classification:** DS-03 Proveedores, DS-22 Contratos con proveedores and DS-23 Inventario de activos.
- Assigning the owners and classifications is for the areas to decide.

**The rest of the 21 signals**
- 3 policy reviews overdue, 3 retention periods exceeded, 3 personal-data bases not registered and 4 report terms not in the glossary.
- 1 AI use without an owner and 1 using personal data without a legal basis.
- These aren't in the report; they're in `resultados.json` and come out in the other checks.

Files are in `<espacio>/`:
- `.criterio/gobierno/901555777/config.json`
- `estado-datos/901555777-banco-cordillera-sintetico/gobierno/2026-11/reporte-catalog-check.md`
- `estado-datos/901555777-banco-cordillera-sintetico/gobierno/2026-11/resultados.json`
- `estado-datos/901555777-banco-cordillera-sintetico/corridas/salida-governance-setup.md`

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that's how others who need it find it.