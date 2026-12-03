# /criterio-security:risk-register 

Hay una aceptación de riesgo vencida; la decisión de volver a revisarla es de una persona, no del agente.

# El registro de riesgos · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `risk-register`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-31 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | — | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |

## El resultado

| Riesgo | Decisión | Aceptado por | Revisión |
|---|---|---|---|
| RSK-SEG-31 · Autenticación simple en consola legacy interna | Aceptar | CISO | 2026-08-31 |
| RSK-SEG-32 · Cifrado TLS 1.2 en lugar de 1.3 en API secundaria | Aceptar | CISO | 2026-12-31 |

Ningún riesgo lo acepta el agente: aquí se dice qué aceptación pasó su fecha de revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

---
Corrida registrada como `2026-10-15-risk-register-1`. Los términos ya estaban vigentes (aceptados en la versión 2.1.0), así que no tuve que registrar ninguna aceptación nueva.