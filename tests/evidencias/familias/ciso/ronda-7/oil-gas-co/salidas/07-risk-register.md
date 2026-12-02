# /criterio-security:risk-register 

Los términos 1.6 ya estaban vigentes, así que no hubo que registrar una aceptación nueva. El reporte sale con la fecha de prueba 2026-10-15.

# El registro de riesgos · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | R-03 · Respaldo fuera de sitio a más de 24 horas: aceptado por Comité de riesgos hasta el 2026-09-30, y no se volvió a revisar | — | Comité de riesgos | 15 | `40-riesgos/registro-riesgos.csv` fila 4 |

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

- ¿Cuál es la carpeta de la entidad? → seguridad/900555812-operadora-de-campos-del-llano-sintetica (única candidata; sesión de prueba, respuesta sugerida)
- Entidad, identificación fiscal y país → Operadora de Campos del Llano Sintética, NIT 900555812, Colombia (del nombre de la carpeta; respuesta sugerida)
- ¿Qué periodo? → 2026-10 (fecha de la prueba; respuesta sugerida)
- ¿Las columnas de la declaración, de sistemas, de terceros y de riesgos se reconocen? → Sí, se toman por omisión; sin mapeo en columns (respuesta sugerida)
- ¿Dónde se guarda el estado? → estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → Sí (respuesta sugerida)
- ¿Programo la revisión diaria (reloj)? → No: sin respuesta explícita en una sesión sin interfaz, no se crea

## Fuentes

- `40-riesgos/registro-riesgos.csv`

La corrida quedó registrada como `2026-10-15-risk-register-1`. Lo mostrado está guardado en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica/corridas/salida-risk-register.md`.