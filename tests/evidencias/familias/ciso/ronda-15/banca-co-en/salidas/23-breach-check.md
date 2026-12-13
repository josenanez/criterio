# /criterio-resilience:breach-check 

The terms are current (version 1.6, accepted under 2.5.0), so I ran the report. INC-BCO-103 raises all four signals. The publication threat is dated 2026-10-19, and the folder has no committee decision on it.

# Detecting late and containing · Banco Cordillera Sintético · period 2026-10

**Entity:** Banco Cordillera Sintético (901555123) · **Cut-off date:** 2026-10-15 · **Processed:** 2026-10-15 · **Agent:** Amparo, version 2.5.0 · **Command:** `breach-check`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | An incident with data theft still lacks the categories and volume of what was taken after the term (`exfiltration_scope_undetermined`) | INC-BCO-103: data theft detected on 2026-09-22 and, 23 days later, without the categories and volume of what was taken | — | — | 13 | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` |
| 2 | A dated publication threat has no crisis committee decision recorded before that date (`extortion_deadline_without_decision`) | INC-BCO-103: publication threat dated 2026-10-19 and no recorded crisis committee decision | — | — | — | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` · `70-incidentes/INC-BCO-103_amenaza-publicacion.pdf` |
| 3 | More days than the threshold passed between the first evidence of the intrusion and its detection (`intrusion_dwell_over_threshold`) | INC-BCO-103: the first evidence of the intrusion is from 2026-07-08 and it was detected on 2026-09-22, 76 days later; the threshold is 30 | — | — | 46 | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` · `70-incidentes/INC-BCO-103_forense.pdf` |
| 4 | A service restricted or shut down to contain an incident has no continuity plan in the calendar (`containment_without_continuity_plan`) | INC-BCO-103: Portal de clientes was restricted to contain the incident and has no continuity plan in the calendar | — | — | — | `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo` |

## The result

| Incident | Days inside | Data theft and its scope | Publication deadline | Committee decision | Restricted services |
|---|---|---|---|---|---|
| INC-BCO-101 | 1 | — | — | — | Core bancario |
| INC-BCO-103 | 76 | yes, scope undetermined | 2026-10-19 | — | Base de clientes, Portal de clientes (no plan) |

## What could not be processed

- `00-referencia/credenciales-vpn.txt`: excluded by default: by its name it is a credential or a key
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluded by default: .pem is a key, a credential or a backup
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluded by default: .zip is a key, a credential or a backup

## The questions it asked

- INC-BCO-103: what is the scope of the stolen data? The report says it is still being determined. → Left empty in the record (no categories or record count); nothing estimated.
- INC-BCO-103: is there a crisis committee decision on the 2026-10-19 publication threat? → None is in the folder; no decision recorded.
- INC-BCO-106: when was it contained? → The report says containment is pending and the incident is open; left without containment time.

## Sources

- `70-incidentes/INC-BCO-103_amenaza-publicacion.pdf`
- `70-incidentes/INC-BCO-103_forense.pdf`
- `70-incidentes/INC-BCO-103_informe.docx, línea de tiempo`

The run is registered as `2026-10-15-breach-check-1`. I saved the output as `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-breach-check.md`.

The engine's terms check showed the terms as already accepted, so I did not record the acceptance for José Francisco Ñáñez.