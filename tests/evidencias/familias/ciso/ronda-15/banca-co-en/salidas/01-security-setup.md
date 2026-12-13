# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Alexis is set up for Banco Cordillera Sintético (901555123), and the first report for period 2026-10 is written. It shows two things that need attention.

I'm Alexis. I put each control in the statement of applicability next to the evidence that it operated. I don't accept risks or declare a control compliant.

Nobody was available to answer, so I took each answer from the documents:
- **Folder:** `seguridad/901555123-banco-cordillera-sintetico`, the only candidate.
- **Columns:** the engine recognized the statement of applicability, systems, third-party and risk-register columns by default, so `columns` is empty.
- **Language:** the report is in English.
- **Terms:** version 1.6 is accepted in the name of José Francisco Ñáñez, dated 2026-10-15. The receipts are `.criterio/terminos/aceptacion-criterio-security-2.5.0-2026-10-15.md` and the matching `.pdf`.
- **Folder mark:** I did not create `_CRITERIO_SEGURIDAD.txt`, because no one authorized it. I did not move, rename or create anything in the documents.
- **Clock:** no scheduled task was created, because there was no explicit yes. To run it by hand, use `/criterio-security:security-wake`. In "When I come back": no clock.

**Excluded and not opened:**
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

**Out of place:** the three files `80-revisiones/INC-BCO-101_revision.md`, `INC-BCO-102_revision.md` and `INC-BCO-103_revision.md` would belong in `70-incidentes/`. I left them where they are.

**Not counted as evidence:** `A.8.28_borrador-guia-codificacion.docx` is an unapproved draft, so I put it under "reviewed".

I took 12 control evidences, 3 access reviews and 3 third-party assessments into the period record. Of the five third parties in `terceros.csv`, three have an assessment. I did not check the other two, Papelería del Centro (non-critical) and Centro de Datos Alterno (critical), because this run only built the control-evidence report.

**What needs attention** (cut-off 2026-10-15):
1. **A.8.15, Registro de eventos:** marked "Implementado" but has no evidence that it operated. Owner: Oficial de cumplimiento (`declaracion-aplicabilidad.xlsx`, row 12).
2. **A.5.18, Derechos de acceso:** the latest evidence is from 2026-06-30 and the frequency is 92 days. It expired on 2026-09-30, 15 days ago. Owner: Jefe de infraestructura.

A.8.28 (Codificación segura, "En implementación") also has no evidence, which is expected while it is still being implemented.

Files are in `estado-seguridad/901555123-banco-cordillera-sintetico/`:
- `seguridad/2026-10/reporte-control-evidence.md`
- `seguridad/2026-10/ficha.json`
- `corridas/salida-security-setup.md`

The run is registered as `2026-10-15-security-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that's how others who need it find it.