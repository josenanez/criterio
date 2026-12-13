# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Alexis is set up for Banco Cordillera (sintético), tax ID 901555123, period 2026-10, and the first period record and report are written. The report lists two items that need attention. The engine found 13 signals in total.

**How I set it up**
- **Entity and language:** I took the entity from the folder name and wrote the report in English.
- **Terms:** José Francisco Ñáñez accepted terms v1.6 on 2026-10-15. The receipt is in `.criterio/terminos/aceptacion-criterio-security-2.5.0-2026-10-15.md` and `.pdf`.
- **Columns:** I left `columns` empty, so the engine recognised the tables by their default headers. I couldn't open the statement of applicability workbook myself because `openpyxl` isn't installed. The engine still read it: the report lists 14 controls.
- **Folder mark and clock:** I left no folder mark and created no scheduled task. Nobody could say yes in this test session.
- **Not opened (excluded):**
  - `00-referencia/credenciales-vpn.txt`
  - `10-controles/A.8.24_certificados/servidor-web.pem`
  - `90-continuidad/respaldo-correo-2026-06-20.zip`
- **Not moved:** the three files in `80-revisiones/` look like they belong in `70-incidentes/`. I moved nothing.
- **Not used as evidence:** `A.8.28_borrador-guia-codificacion.docx` is an unsigned draft. I logged it as reviewed, not as evidence.
- **Period record:** I entered 12 pieces of control evidence, 3 access reviews and 3 third-party assessments.

**What needs attention (control evidence, 2026-10)**
1. **A.8.15 Registro de eventos:** the statement marks it Implementado, but there is no evidence that it operated (`declaracion-aplicabilidad.xlsx` row 12).
2. **A.5.18 Derechos de acceso:** the last evidence is from 2026-06-30. It expired on 2026-09-30, 15 days before the cut-off.

The other signals the engine computed:
- 1 expired exception and 1 exception without approval
- 1 payment segregation-of-duties conflict
- 1 vendor remote access without control
- 1 inactive guest account
- 2 overdue access reviews
- 2 overdue third-party assessments
- 1 expired risk acceptance
- 1 control with no owner assigned

I don't accept risks or declare any control compliant. Each of these needs a person's decision.

The full report is `estado-seguridad/901555123-banco-cordillera-sintetico/seguridad/2026-10/reporte-control-evidence.md`. The run is registered as `2026-10-15-security-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.

**When I come back:** no clock. To run it by hand: `/criterio-security:security-wake`.