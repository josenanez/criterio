# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Alexis is set up for Banco Cordillera (sintético), tax ID 901555123, country CO, period 2026-10, with the report in English. The first control-evidence report found two things that need attention and one control with no evidence.

**What I decided without anyone to ask:**
- **Folder:** it was the only candidate, so I took `seguridad/901555123-banco-cordillera-sintetico`, which holds 64 documents.
- **Columns:** the engine recognizes the statement of applicability, systems, third parties and risk register columns by default. Its `config` check passed with no problems.
- **Terms:** version 1.6 is recorded as accepted by José Francisco Ñáñez on 2026-10-15. The receipt is `.criterio/terminos/aceptacion-criterio-security-2.4.0-2026-10-15.md`, with a PDF alongside.
- **Folder mark:** I did not leave `_CRITERIO_SEGURIDAD.txt` in the documents folder, because no one could authorize writing there.
- **Reminder:** no scheduled daily check was set up, since no one could confirm one. You can run it by hand with `/criterio-security:security-wake`.

**What I did not open:** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` and `90-continuidad/respaldo-correo-2026-06-20.zip`. The engine excludes them as credentials, a key and a backup.

**Out of place:** the three `INC-BCO-101`, `102` and `103` `_revision.md` files in `80-revisiones/` would belong in `70-incidentes/`. I moved nothing.

**First report (control-evidence):**
- **No evidence:** A.8.15 Registro de eventos is marked "Implementado" in the statement of applicability, but the record has no evidence that it operated.
- **Stale evidence:** the latest A.5.18 Derechos de acceso evidence is from 2026-06-30. It expired on 2026-09-30 and is 15 days past due.
- **A.8.16:** its evidence expires on 2026-10-16.
- **A.8.28:** it has no evidence because it is "En implementación", and its only document is an unsigned draft, which I did not count.
- **All signals:** the engine computed 10 in total. The other signals are:
  - 1 expired exception
  - 1 exception without approval
  - 2 overdue access reviews
  - 2 overdue third-party assessments
  - 1 expired risk acceptance
  - 1 control without an owner

The report does not declare any control compliant.

The period record has 12 control evidences, 3 access reviews and 3 third-party assessments. It is at `estado-seguridad/901555123-banco-cordillera-sintetico/seguridad/2026-10/ficha.json`.

The configuration is at `.criterio/seguridad/901555123/config.json`. The run is registered as `2026-10-15-security-setup-1`.

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: it helps others who need it find it.