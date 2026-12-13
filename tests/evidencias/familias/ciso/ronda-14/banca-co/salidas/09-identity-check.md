# /criterio-security:identity-check 

Los términos están vigentes (versión 1.6) y la corrida quedó registrada como `2026-10-15-identity-check-1`. Hay tres casos que atender, cada uno con su cita. Como nadie podía responder, dejé las dos preguntas del motor en "No".

**Lo que hay que atender**

| # | Caso | Cita |
|---|---|---|
| 1 | `jefe_tesoreria` puede iniciar y aprobar pagos en Banca empresarial. | `20-accesos/facultades-pago.csv` fila 3 |
| 2 | El acceso remoto de Mantenimiento de climatización al Centro de datos (OT) está habilitado sin vencimiento. | `20-accesos/accesos-remotos.xlsx` fila 3 |
| 3 | `consultor_erp_bco_test#EXT#@bco.test` es un invitado habilitado sin inicio de sesión desde el 2026-05-20: 148 días, con umbral de 90. | `20-accesos/usuarios.csv` fila 5 |

**Lo que no se procesó**

El motor excluyó tres archivos por ser credenciales, llaves o respaldos, y no los abrí:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

Pasé `--today 2026-10-15` en todas las llamadas que lo aceptan. La aceptación de los términos con el nombre de José Francisco Ñáñez no la registré, porque el motor ya los daba por aceptados (instalada 2.5.0) y no me lo pidió.

No desactivé cuentas ni reasigné funciones.

El reporte completo, tal como lo muestra el motor, está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-identity-check.md`.