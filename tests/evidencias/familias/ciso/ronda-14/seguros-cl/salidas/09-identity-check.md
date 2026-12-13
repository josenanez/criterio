# /criterio-security:identity-check 

Los términos están vigentes (versión 1.6, aceptados en 2.5.0), así que el comando corrió. Registré la aceptación que mencionabas con la fecha 2026-10-15 y el nombre José Francisco Ñáñez. No hizo falta aceptarla de nuevo, porque ya constaba.

# Las identidades de afuera · Seguros del Sur (sintéticos) · periodo 2026-10

**Entidad:** Seguros del Sur (sintéticos) (965123456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.5.0 · **Comando:** `identity-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La misma identidad puede iniciar y aprobar pagos en el mismo sistema (`payment_sod_conflict`) | jefe_tesoreria puede iniciar y aprobar pagos en Banca empresarial | — | — | — | `20-accesos/facultades-pago.xlsx` fila 3 |
| 2 | Una cuenta de invitado habilitada no está en el registro de invitados, no tiene patrocinador o ya venció (`guest_account_unowned`) | consultor_erp_seg_test#EXT#@seg.test: el registro lo daba de alta hasta el 2026-08-31 y sigue habilitado | — | Gerente de tecnología | 45 | `20-accesos/usuarios.csv` fila 5 · `20-accesos/invitados.xlsx` fila 3 |
| 3 | Un agente de IA en uso no tiene dueño, identidad propia o registro de su actividad (`ai_agent_without_controls`) | Bot de conciliación: agente de IA en uso sin dueño, sin registro de su actividad | — | — | — | `20-accesos/agentes-ia.xlsx` fila 4 |

## El resultado

| Invitado | Último inicio de sesión | Patrocinador | Vence |
|---|---|---|---|
| auditor_externo_seg_test#EXT#@seg.test | 2026-10-01 | Contraloría | 2027-03-31 |
| consultor_erp_seg_test#EXT#@seg.test | 2026-09-22 | Gerente de tecnología | 2026-08-31 |

| Identidad | Sistema | Inicia y aprueba pagos |
|---|---|---|
| jefe_tesoreria | Banca empresarial | sí |

| Tercero | Sistema | Tipo | Aprobado por | Vence |
|---|---|---|---|---|
| Soporte del core | Sistema de pólizas | TI | Gerente de tecnología | 2027-03-31 |
| Mantenimiento de climatización | Centro de datos | OT | Jefe de infraestructura | 2027-01-31 |

| Agente de IA | Dueño | Identidad | Permisos | Registro de actividad |
|---|---|---|---|---|
| Asistente de reportes | Gerente de riesgos | svc-agente-reportes@seg.test | lectura de reportes | sí |
| Bot de conciliación | — | svc-bot-conciliacion@seg.test | escritura contable | no |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-accesos/agentes-ia.xlsx`
- `20-accesos/facultades-pago.xlsx`
- `20-accesos/invitados.xlsx`
- `20-accesos/usuarios.csv`

La corrida quedó registrada como `2026-10-15-identity-check-1`, con su salida en `estado-seguridad/965123456-seguros-del-sur-sinteticos/corridas/salida-identity-check.md`.