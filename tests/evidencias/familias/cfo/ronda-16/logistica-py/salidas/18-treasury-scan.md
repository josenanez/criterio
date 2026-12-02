# /criterio-treasury:treasury-scan 

Los términos están vigentes. No hay archivos nuevos, cambiados ni borrados desde la corrida anterior, y el motor encontró tres señales en el periodo 2026-09.

En la fila 2 de `00-referencia/politica-tesoreria.csv`, el mínimo de caja de andino-16301 está escrito como número negativo. El motor lo compara tal cual, así que quien redactó la política debería confirmar que ese valor es el correcto.

# Qué cambió en la tesorería · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `treasury-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Quien aprueba un pago no tiene la facultad según la matriz de firmas, o no está en ella (`signatory_without_authority`) | pago P-3 por 144.000.000,00: lo aprobó Carlos Paz, que no está en la matriz de firmas | 144.000.000,00 | Carlos Paz | — | `2026-09/60-tesoreria/programa-pagos.csv` fila 4 |
| 2 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-16301: saldo -82.620.000,00 PYG, bajo el mínimo de -54.096.000,00 | 28.524.000,00 | — | — | `2026-09/20-bancos/andino-16301/extracto.xlsx` fila 16 · `00-referencia/politica-tesoreria.csv` fila 2 |
| 3 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | la posición en USD equivale a 2.700.000.000.000,00 PYG, sobre el límite de 1.350.000.000.000,00 | 1.350.000.000.000,00 | — | — | `2026-09/20-bancos/pacifico-16302/extracto.xlsx` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-16301/extracto.xlsx`
- `2026-09/20-bancos/pacifico-16302/extracto.xlsx`
- `2026-09/60-tesoreria/programa-pagos.csv`

---

La corrida quedó registrada como `2026-10-06-treasury-scan-1`, con 3 hallazgos. La salida está en `<espacio>/estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-treasury-scan.md`.