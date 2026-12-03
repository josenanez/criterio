# /criterio-security:risk-register 

Una aceptación de riesgo, la de R-03, pasó su fecha de revisión y no se volvió a revisar; la decisión sobre ella es del Comité de riesgos. El agente no acepta ni cierra ningún riesgo. Los términos estaban vigentes y quedaron registrados a nombre de José Francisco Ñáñez para esta prueba.

# El registro de riesgos · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `risk-register`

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

- ¿La carpeta de la entidad es seguridad/901999123-operador-de-fibra-del-pacifico-sintetico (la única candidata)? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿La entidad es Operador de Fibra del Pacífico Sintético, NIT 901999123, Colombia? → Sí (respuesta sugerida a partir del nombre de la carpeta; sesión de prueba sin interfaz)
- ¿El periodo es 2026-10? → Sí (respuesta sugerida a partir de la fecha de la prueba; sesión de prueba sin interfaz)
- ¿Las columnas reconocidas en la declaración de aplicabilidad, sistemas, terceros y registro de riesgos son las correctas? → Sí: el motor las reconoce por su nombre, sin mapeo en columns (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Guardo lo que encuentro en estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Acepta los términos versión 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Creo una tarea programada los días hábiles a las 7:00? → No (sin sí explícito en una sesión sin interfaz: sin reloj)

## Fuentes

- `40-riesgos/registro-riesgos.xlsx`