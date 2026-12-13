# /criterio-security:identity-check 

The identity check found three signals for 2026-10. The run is recorded as `2026-10-15-identity-check-1`.

The terms were already accepted (version 2.5.0), so I didn't record a new acceptance. I disabled no accounts and reassigned no roles.

# Identities from outside · Banco Cordillera (sintético) · period 2026-10

**Entity:** Banco Cordillera (sintético) (901555123) · **Cut-off date:** 2026-10-15 · **Processed:** 2026-10-15 · **Agent:** Alexis, version 2.5.0 · **Command:** `identity-check`

## What needs attention

| # | Signal | What | Amount | Owner | Days | Citation |
|---|---|---|---|---|---|---|
| 1 | The same identity can initiate and approve payments in the same system (`payment_sod_conflict`) | jefe_tesoreria can initiate and approve payments in Banca empresarial | — | — | — | `20-accesos/facultades-pago.csv` row 3 |
| 2 | A third party's remote access to a system is still enabled with no approver, no expiry or past its expiry (`vendor_remote_access_uncontrolled`) | Mantenimiento de climatización → Centro de datos (OT): remote access enabled with no expiry | — | — | — | `20-accesos/accesos-remotos.xlsx` row 3 |
| 3 | An enabled guest account has not signed in for longer than the threshold, or never did (`guest_account_inactive`) | consultor_erp_bco_test#EXT#@bco.test: enabled guest with no sign-in since 2026-05-20; the threshold is 90 days | — | — | 148 | `20-accesos/usuarios.csv` row 5 |

## The result

| Guest | Last sign-in | Sponsor | Expires |
|---|---|---|---|
| auditor_externo_bco_test#EXT#@bco.test | 2026-10-01 | Contraloría | 2027-03-31 |
| consultor_erp_bco_test#EXT#@bco.test | 2026-05-20 | Gerente de tecnología | 2027-01-31 |

| Identity | System | Initiates and approves payments |
|---|---|---|
| jefe_tesoreria | Banca empresarial | yes |

| Third party | System | Type | Approved by | Expires |
|---|---|---|---|---|
| Soporte del core | Core bancario | TI | Gerente de tecnología | 2027-03-31 |
| Mantenimiento de climatización | Centro de datos | OT | Jefe de infraestructura | — |

| AI agent | Owner | Identity | Permissions | Activity log |
|---|---|---|---|---|
| Asistente de reportes | Gerente de riesgos | svc-agente-reportes@bco.test | lectura de reportes | yes |

## What could not be processed

- `00-referencia/credenciales-vpn.txt`: excluded by default: by its name it is a credential or a key
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluded by default: .pem is a key, a credential or a backup
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluded by default: .zip is a key, a credential or a backup

## The questions it asked

- Which entity folder and tax ID? (single candidate) → seguridad/901555123-banco-cordillera-sintetico, tax ID 901555123
- Mark the folder with _CRITERIO_SEGURIDAD.txt? → No: no one to confirm in this test session; no mark left
- Schedule the daily clock task? → No: no explicit yes in this test session; no clock created

## Sources

- `20-accesos/accesos-remotos.xlsx`
- `20-accesos/facultades-pago.csv`
- `20-accesos/usuarios.csv`

I saved the report in `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-identity-check.md`. I added a two-line note above its heading, so the file isn't identical to the engine's output.