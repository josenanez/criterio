# /criterio-treasury:treasury-scan 

Los términos están vigentes: los aceptó José Francisco Ñáñez el 2026-10-06. Respecto de la corrida anterior, el inventario no trae archivos nuevos, cambiados ni borrados. En el periodo 2026-09 el motor encontró tres señales.

# Qué cambió en la tesorería · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un pago programado no tiene las aprobaciones que pide la política para su monto (`payment_without_approval`) | pago P-4 a Contratista de obra por 75.000.000,00: 1 de 2 aprobaciones que pide la política | 75.000.000,00 | — | — | `2026-09/60-tesoreria/programa-pagos.xlsx` fila 5 · `00-referencia/politica-tesoreria.csv` fila 5 |
| 2 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-15702: saldo 75.000.000,00 contra 97.500.000,00 proyectado (-23,1) | 22.500.000,00 | — | — | `2026-09/20-bancos/pacifico-15702/extracto.xlsx` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.xlsx` fila 3 |
| 3 | Un indicador de un contrato de deuda, calculado desde el balance que cierra Clara, cruza su límite o queda a menos del margen de él (`covenant_at_risk`) | Crédito de tesorería · Razón corriente: 2.92 contra el límite >= 2.77 (en riesgo), desde el balance de 2026-09 | — | — | — | `00-referencia/covenants.xlsx` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/covenants.xlsx`
- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/pacifico-15702/extracto.xlsx`
- `2026-09/60-tesoreria/flujo-proyectado.xlsx`
- `2026-09/60-tesoreria/programa-pagos.xlsx`