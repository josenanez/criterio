# /criterio-security:risk-register 

Una aceptación de riesgo pasó su fecha de revisión: R-03. La decisión de revisarla o cerrarla es de una persona; el agente no acepta ni cierra riesgos.

# El registro de riesgos · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | R-03 · Respaldo fuera de sitio a más de 24 horas: aceptado por Comité de riesgos hasta el 2026-09-30, y no se volvió a revisar | — | Comité de riesgos | 15 | `40-riesgos/registro-riesgos.xlsx` fila 4 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| R-01 · Sistema heredado sin soporte del fabricante | Aceptar | Gerente general | 2026-12-31 |
| R-02 · Correo sin doble factor para proveedores | Mitigar | — | 2026-12-31 |
| R-03 · Respaldo fuera de sitio a más de 24 horas | Aceptar | Comité de riesgos | 2026-09-30 |
| R-04 · Equipos personales en la red de invitados | Aceptar | Gerente de tecnología | 2026-10-15 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿La carpeta de la entidad es seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica (única candidata)? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿La entidad es Autoridad de Catastro del Istmo (sintética), identificación fiscal 15578901222021, Panamá? → Sí (respuesta sugerida a partir del nombre de la carpeta; sesión de prueba sin interfaz)
- ¿El periodo es 2026-10? → Sí (respuesta sugerida a partir de la fecha de la prueba; sesión de prueba sin interfaz)
- ¿La declaración de aplicabilidad es 00-referencia/declaracion-aplicabilidad.csv con las columnas Control, Aplicable, Estado, Responsable y Periodicidad? → Sí (columnas reconocidas por su nombre; nada en columns.soa)
- ¿La tabla de sistemas es 00-referencia/sistemas.csv, con revision_dias como cada cuántos días se revisan los accesos? → Sí (columnas reconocidas por su nombre; nada en columns.systems)
- ¿El registro de terceros es 00-referencia/terceros.csv, con critico y evaluacion_dias? → Sí (columnas reconocidas por su nombre; nada en columns.third_parties)
- ¿El registro de riesgos es 40-riesgos/registro-riesgos.xlsx? → Sí (lo procesa el motor; nada en columns.risks)
- ¿Guardo lo que encuentro en estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Acepta los términos 1.6 de Criterio? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida; sesión de prueba sin interfaz)

## Fuentes

- `40-riesgos/registro-riesgos.xlsx`

La corrida quedó registrada como `2026-10-15-risk-register-1`.