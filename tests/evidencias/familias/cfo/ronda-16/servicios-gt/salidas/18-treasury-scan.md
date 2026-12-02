# /criterio-treasury:treasury-scan 

Los términos siguen vigentes (José Francisco Ñáñez los aceptó el 2026-10-06), así que no hubo que registrarlos otra vez. No llegó ningún archivo nuevo ni cambió ninguno desde la corrida anterior. El cálculo del periodo 2026-09 encontró tres cosas que atender.

# Qué cambió en la tesorería · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella (`signatory_without_authority`) | pago P-3 por 108,000.00: lo aprobó Carlos Paz, que no está en la matriz de firmas | 108,000.00 | Carlos Paz | — | `2026-09/60-tesoreria/programa-pagos.xlsx` fila 4 |
| 2 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-15101: saldo 67,258.80 GTQ, bajo el mínimo de 89,710.56 | 22,451.76 | — | — | `2026-09/20-bancos/andino-15101/extracto.csv` fila 17 · `00-referencia/politica-tesoreria.csv` fila 2 |
| 3 | Una obligación de deuda o una inversión vence dentro de los días configurados (`maturity_near`) | Crédito de tesorería (deuda, Banco del Norte) vence el 2026-10-26, en 20 días | 3,600,000.00 | — | 20 | `00-referencia/registro-deuda.csv` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `00-referencia/registro-deuda.csv`
- `2026-09/20-bancos/andino-15101/extracto.csv`
- `2026-09/60-tesoreria/programa-pagos.xlsx`

---

La corrida quedó registrada como `2026-10-06-treasury-scan-1`, con 3 hallazgos. Esta salida está guardada en `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos/corridas/salida-treasury-scan.md`.