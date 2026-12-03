# /criterio-security:risk-register 

Los términos están vigentes (versión 1.6, aceptada por José Francisco Ñáñez el 2026-10-15), así que el motor generó el reporte. Una aceptación de riesgo pasó su fecha de revisión. La decisión sobre ella es de una persona.

# El registro de riesgos · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-11 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | — | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| RSK-SEG-11 · Autenticación simple en consola legacy interna | Aceptar | CISO | 2026-08-31 |
| RSK-SEG-12 · Cifrado TLS 1.2 en lugar de 1.3 en API secundaria | Aceptar | CISO | 2026-12-31 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

La corrida quedó registrada como `2026-10-15-risk-register-1`. El motor la contó con 8 hallazgos, aunque este reporte muestra una sola señal. No revisé de dónde sale esa cifra.

El reporte está en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/seguridad/2026-10/reporte-risk-register.md`. Lo mostrado quedó en `corridas/salida-risk-register.md`, en la misma carpeta de estado.