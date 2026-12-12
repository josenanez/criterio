# /criterio-treasury:treasury-scan 

El escaneo de tesorería de Banco Andino para 2026-09 encontró cinco señales. No hay archivos nuevos ni cambiados desde la corrida anterior. Los términos (v1.6) ya estaban vigentes, así que no hizo falta registrar una aceptación.

# Qué cambió en la tesorería · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un pago programado no tiene las aprobaciones que pide la política para su monto (`payment_without_approval`) | pago P-4 a Contratista de obra por 30.000.000,00: 1 de 2 aprobaciones que pide la política | 30.000.000,00 | — | — | `2026-09/60-tesoreria/programa-pagos.xlsx` fila 5 · `00-referencia/politica-tesoreria.csv` fila 5 |
| 2 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-1101: saldo 13.273.400,00 COP, bajo el mínimo de 16.928.080,00 | 3.654.680,00 | — | — | `2026-09/20-bancos/andino-1101/extracto.xlsx` fila 17 · `00-referencia/politica-tesoreria.csv` fila 2 |
| 3 | Un pago recibido no está aplicado a ninguna factura u obligación (`payment_unidentified`) | el pago R-05 del 2026-09-27 por 300.000,00 no está aplicado a ninguna factura | 300.000,00 | — | — | `2026-09/60-tesoreria/recaudo/recaudos.csv` fila 6 |
| 4 | Un indicador de un contrato de deuda, calculado desde el balance que cierra Clara, cruza su límite o queda a menos del margen de él (`covenant_at_risk`) | Crédito de tesorería · Razón corriente: 3.07 contra el límite >= 2.92 (en riesgo), desde el balance de 2026-09 | — | — | — | `00-referencia/covenants.csv` fila 2 |
| 5 | Una promesa de pago venció y lo pagado no la cubre (`promise_broken`) | 11001 prometió pagar 2.400.000,00 el 2026-09-20 y pagó 0,00 | 2.400.000,00 | — | 16 | `2026-09/60-tesoreria/recaudo/gestiones.csv` fila 4 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/covenants.csv`
- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-1101/extracto.xlsx`
- `2026-09/60-tesoreria/programa-pagos.xlsx`
- `2026-09/60-tesoreria/recaudo/gestiones.csv`
- `2026-09/60-tesoreria/recaudo/recaudos.csv`

La salida quedó guardada en `estado-finanzas/900123456-banco-andino/corridas/salida-treasury-scan.md`. La corrida quedó registrada como `2026-10-06-treasury-scan-1` con 5 hallazgos.