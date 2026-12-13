# /criterio-security:identity-check 

Los términos están vigentes (versión 1.6, aceptados con la versión 2.5.0). El reporte de identidades externas del periodo 2026-10, con corte al 2026-10-15, no tiene nada abierto.

# Las identidades de afuera · Cooperativa Control Sintética · periodo 2026-10

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.5.0 · **Comando:** `identity-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Invitado | Último inicio de sesión | Patrocinador | Vence |
|---|---|---|---|
| auditor_externo_ctl_test#EXT#@ctl.test | 2026-10-01 | Contraloría | 2027-03-31 |
| consultor_erp_ctl_test#EXT#@ctl.test | 2026-09-22 | Gerente de tecnología | 2027-01-31 |

| Tercero | Sistema | Tipo | Aprobado por | Vence |
|---|---|---|---|---|
| Soporte del core | Core de la cooperativa | TI | Gerente de tecnología | 2027-03-31 |
| Mantenimiento de climatización | Centro de datos | OT | Jefe de infraestructura | 2027-01-31 |

| Agente de IA | Dueño | Identidad | Permisos | Registro de actividad |
|---|---|---|---|---|
| Asistente de reportes | Gerente de riesgos | svc-agente-reportes@ctl.test | lectura de reportes | sí |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → No (sesión sin interfaz: nadie autorizó crear la marca)
- ¿Crea el reloj diario? → No (sesión sin interfaz: nadie lo pidió)

## Fuentes

- Sin documentos citados.

La salida quedó guardada en `estado-seguridad/900777888-cooperativa-control-sintetica/corridas/salida-identity-check.md`. La corrida quedó registrada como `2026-10-15-identity-check-1`, con 0 hallazgos.

No registré ninguna aceptación de términos, porque ya estaban vigentes y el comando no la pidió.