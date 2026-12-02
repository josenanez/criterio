# /criterio-treasury:treasury-scan 

Los términos están vigentes: versión 1.6, aceptados con la versión 1.8.0, así que no hubo que registrar la aceptación de nuevo. Frente a la corrida anterior no hay archivos nuevos, cambiados ni borrados. Procesé 2026-09, el periodo más reciente de la carpeta, y salieron tres señales.

# Qué cambió en la tesorería · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | la posición en USD equivale a 152.250.000.000,00 ARS, sobre el límite de 76.125.000.000,00 | 76.125.000.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |
| 2 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-17302: saldo 105.000.000,00 contra 136.500.000,00 proyectado (-23,1) | 31.500.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.csv` fila 3 |
| 3 | Un indicador de un contrato de deuda, calculado desde el balance que cierra Clara, cruza su límite o queda a menos del margen de él (`covenant_at_risk`) | Crédito de tesorería · Razón corriente: 2.78 contra el límite >= 2.64 (en riesgo), desde el balance de 2026-09 | — | — | — | `00-referencia/covenants.xlsx` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/covenants.xlsx`
- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/pacifico-17302/extracto.pdf`
- `2026-09/60-tesoreria/flujo-proyectado.csv`

---

La corrida quedó registrada como `2026-10-06-treasury-scan-1`. Lo que se mostró está en `<espacio>/estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-treasury-scan.md`.