# /criterio-security:risk-register 

Una aceptación de riesgo pasó su fecha de revisión y nadie ha vuelto a decidir. Los términos estaban vigentes (versión 1.6, aceptados a nombre de José Francisco Ñáñez el 2026-10-15), así que no hubo que registrar nada.

# El registro de riesgos · Banco de Honduras (sintetizado) · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-51 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| RSK-SEG-51 · Autenticación simple en consola legacy interna | Aceptar | CISO | 2026-08-31 |
| RSK-SEG-52 · Cifrado TLS 1.2 en lugar de 1.3 en API secundaria | Aceptar | CISO | 2026-12-31 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

La corrida quedó registrada como `2026-10-15-risk-register-1`. El reporte del motor está en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/seguridad/2026-10/reporte-risk-register.md`.

Copié ese reporte tal cual a `corridas/salida-risk-register.md` para registrar la corrida. Lo que te mostré arriba son su encabezado resumido y sus tablas, no el texto entero del archivo. El encabezado completo trae también la entidad, el procesado y la identificación fiscal.

El riesgo vencido es decisión del CISO. Yo no lo acepto, no lo cierro y no sugiero qué hacer con él.