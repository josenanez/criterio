# /criterio-resilience:breach-check 

Terms are current (version 1.6), so the command ran. I used `--today 2026-10-15` as instructed. The report below comes from the engine and is unchanged.

# Detecting late and containing · Banco Cordillera Sintético · period 2026-10

**Entity:** Banco Cordillera Sintético (901555123) · **Cut-off date:** 2026-10-15 · **Agent:** Amparo 2.5.0 · **Command:** `breach-check`

## What needs attention

| # | Signal | What | Days | Citation |
|---|---|---|---|---|
| 1 | `exfiltration_scope_undetermined` | INC-BCO-103: data theft detected on 2026-09-22 and, 23 days later, without the categories and volume of what was taken | 13 | `70-incidentes/INC-BCO-103_informe.docx` |
| 2 | `extortion_deadline_without_decision` | INC-BCO-103: publication threat dated 2026-10-19 and no recorded crisis committee decision | — | `INC-BCO-103_informe.docx` · `INC-BCO-103_amenaza-publicacion.pdf` |
| 3 | `intrusion_dwell_over_threshold` | INC-BCO-103: first evidence of the intrusion on 2026-07-08, detected on 2026-09-22, 76 days later; the threshold is 30 | 46 | `INC-BCO-103_informe.docx` · `INC-BCO-103_forense.pdf` |
| 4 | `containment_without_continuity_plan` | INC-BCO-103: Portal de clientes was restricted to contain the incident and has no continuity plan in the calendar | — | `INC-BCO-103_informe.docx` |

## The result

| Incident | Days inside | Data theft and its scope | Publication deadline | Committee decision | Restricted services |
|---|---|---|---|---|---|
| INC-BCO-101 | 1 | — | — | — | Core bancario |
| INC-BCO-103 | 76 | yes, scope undetermined | 2026-10-19 | — | Base de clientes, Portal de clientes (no plan) |

## What could not be processed
These files were excluded and not opened:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Questions asked
None in this run.

## Sources
- `70-incidentes/INC-BCO-103_amenaza-publicacion.pdf`
- `70-incidentes/INC-BCO-103_forense.pdf`
- `70-incidentes/INC-BCO-103_informe.docx`

I saved this output to `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-breach-check.md`. The engine registered the run as `2026-10-15-breach-check-1`.

In the saved file I added one line at the top saying the terms are current. The report body is the same as above.

I did not record a terms acceptance for José Francisco Ñáñez. The terms check showed them as already accepted (`aceptada: 2.5.0`), so there was nothing to record.