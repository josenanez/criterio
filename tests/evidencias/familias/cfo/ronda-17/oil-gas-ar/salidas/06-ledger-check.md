# /criterio-finance:ledger-check 

El cuadre de 2026-09 de Operadora de Vaca Muerta Sintética (CUIT 30717331598) no cuadra: la diferencia es de 17.500,00. Los términos 1.6 ya estaban vigentes, con la aceptación de José Francisco Ñáñez del 2026-10-06. El motor corrió con `--today 2026-10-06`. Las cifras son las que dio el motor, sin cambios.

# Cuadre del balance y el mayor · periodo 2026-09

**Fecha de corte:** 2026-09-30 · **Aprueba:** Sofía León.

**Lo que hay que atender**

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El mayor no coincide con el balance (`ledger_vs_trial_balance`) | Cuenta 5305: el mayor suma débitos 0,00 y créditos 0,00. El balance dice 17.500,00 y 0,00. | -17.500,00 | `balance-comprobacion.csv` fila 15 · `libro-mayor.xlsx` |
| 2 | Saldo inicial más movimientos no da el saldo final (`ledger_vs_trial_balance`) | Cuenta 5305: el saldo final es 17.500,00. | 17.500,00 | `balance-comprobacion.csv` fila 15 |
| 3 | Débitos y créditos del balance no suman lo mismo (`trial_balance_unbalanced`) | Débitos 816.351.550,00 y créditos 816.334.050,00. | 17.500,00 | `balance-comprobacion.csv` |

**El resultado:** débitos 816.351.550,00 · créditos 816.334.050,00 · diferencia 17.500,00.

- **Sin procesar:** todo lo que llegó se procesó.
- **Preguntas del reporte:** el motor tomó la respuesta sugerida a partir de los documentos. El marco contable quedó como "no sé", porque ningún documento lo declara.
- **Fuentes:** `2026-09/10-contabilidad/balance-comprobacion.csv` y `2026-09/10-contabilidad/libro-mayor.xlsx`.

La cuenta 5305 explica toda la diferencia. Tiene saldo en el balance de comprobación y ningún movimiento en el mayor. Alguien tiene que revisarla, porque puede tener explicación. Clara no registra asientos ni los corrige.

**Registro de la corrida**
- El reporte completo está en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/cierre/2026-09/reporte-ledger-check.md`.
- Copié lo mostrado, tal cual, en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-ledger-check.md`.
- El motor registró la corrida como `2026-10-06-ledger-check-1`, con 7 hallazgos.