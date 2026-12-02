# /criterio-treasury:treasury-scan 

Los términos ya estaban aceptados y vigentes, así que no hubo que registrarlos de nuevo. Desde la corrida anterior no llegó ningún archivo nuevo, cambiado ni borrado. Revisé septiembre de 2026, el mes más reciente que hay, y aparecen tres cosas para atender.

# Qué cambió en la tesorería · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella (`signatory_without_authority`) | pago P-3 por 60,000.00: lo aprobó Carlos Paz, que no está en la matriz de firmas | 60,000.00 | Carlos Paz | — | `2026-09/60-tesoreria/programa-pagos.csv` fila 4 |
| 2 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-17901: saldo 14,249.00 PEN, bajo el mínimo de 22,098.80 | 7,849.80 | — | — | `2026-09/20-bancos/andino-17901/extracto.xlsx` fila 16 · `00-referencia/politica-tesoreria.csv` fila 2 |
| 3 | Una obligación de deuda o una inversión vence dentro de los días configurados (`maturity_near`) | Crédito de tesorería (deuda, Banco del Norte) vence el 2026-10-26, en 20 días | 2,000,000.00 | — | 20 | `00-referencia/registro-deuda.xlsx` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `00-referencia/registro-deuda.xlsx`
- `2026-09/20-bancos/andino-17901/extracto.xlsx`
- `2026-09/60-tesoreria/programa-pagos.csv`

---

La corrida quedó registrada como `2026-10-06-treasury-scan-1`, con sus 3 hallazgos. El reporte está en `estado-finanzas/20770000018/tesoreria/2026-09/reporte-treasury-scan.md`.