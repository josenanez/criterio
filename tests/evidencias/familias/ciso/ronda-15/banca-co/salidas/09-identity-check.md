# /criterio-security:identity-check 

Tres casos con cita: una identidad que inicia y aprueba pagos, un acceso remoto sin vencimiento y un invitado inactivo.

# Las identidades de afuera · Banco Cordillera (sintético) · periodo 2026-10

**Entidad:** Banco Cordillera (sintético) (901555123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.5.0 · **Comando:** `identity-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La misma identidad puede iniciar y aprobar pagos en el mismo sistema (`payment_sod_conflict`) | jefe_tesoreria puede iniciar y aprobar pagos en Banca empresarial | — | — | — | `20-accesos/facultades-pago.csv` fila 3 |
| 2 | Un acceso remoto de un tercero a un sistema sigue habilitado sin quién lo aprobó, sin vencimiento o vencido (`vendor_remote_access_uncontrolled`) | Mantenimiento de climatización → Centro de datos (OT): acceso remoto habilitado sin vencimiento | — | — | — | `20-accesos/accesos-remotos.xlsx` fila 3 |
| 3 | Una cuenta de invitado habilitada no inicia sesión hace más del umbral, o nunca lo hizo (`guest_account_inactive`) | consultor_erp_bco_test#EXT#@bco.test: invitado habilitado sin inicio de sesión desde el 2026-05-20; el umbral es de 90 días | — | — | 148 | `20-accesos/usuarios.csv` fila 5 |

## El resultado

| Invitado | Último inicio de sesión | Patrocinador | Vence |
|---|---|---|---|
| auditor_externo_bco_test#EXT#@bco.test | 2026-10-01 | Contraloría | 2027-03-31 |
| consultor_erp_bco_test#EXT#@bco.test | 2026-05-20 | Gerente de tecnología | 2027-01-31 |

| Identidad | Sistema | Inicia y aprueba pagos |
|---|---|---|
| jefe_tesoreria | Banca empresarial | sí |

| Tercero | Sistema | Tipo | Aprobado por | Vence |
|---|---|---|---|---|
| Soporte del core | Core bancario | TI | Gerente de tecnología | 2027-03-31 |
| Mantenimiento de climatización | Centro de datos | OT | Jefe de infraestructura | — |

| Agente de IA | Dueño | Identidad | Permisos | Registro de actividad |
|---|---|---|---|---|
| Asistente de reportes | Gerente de riesgos | svc-agente-reportes@bco.test | lectura de reportes | sí |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta de la entidad? → Sí (sesión sin interfaz: respuesta sugerida)
- ¿Programo el reloj diario de Alexis? → No: el reloj pide un sí explícito y nadie lo dio (sesión sin interfaz)

## Fuentes

- `20-accesos/accesos-remotos.xlsx`
- `20-accesos/facultades-pago.csv`
- `20-accesos/usuarios.csv`

La corrida quedó registrada como `2026-10-15-identity-check-1`.

Dos cosas que no seguí al pie de la letra:
- **Términos:** el motor ya los daba por vigentes (aceptados en la versión 2.5.0). No hubo que registrar la aceptación de José Francisco Ñáñez, y no la registré.
- **Fecha del comando `corrida`:** no sé si acepta `--today`. Lo pasé de todos modos y lo aceptó.