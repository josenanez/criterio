# /criterio-finance:ledger-check 

El balance de septiembre de 2026 no cuadra. La diferencia viene de una sola cuenta, la 5305. Corrí el cuadre sobre 2026-09, el último periodo con contabilidad. Los términos ya estaban vigentes, así que no registré ninguna aceptación nueva.

# Cuadre del balance y el mayor · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `ledger-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: el mayor suma débitos 440.000,00 y créditos 0,00; el balance dice 445.500,00 y 0,00 | -5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` |
| 2 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: saldo inicial más movimientos no da el saldo final (5.500,00) | 5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` fila 15 |
| 3 | Los débitos y los créditos del balance de comprobación no suman lo mismo (`trial_balance_unbalanced`) | débitos 239.000.750,00 y créditos 238.995.250,00: diferencia 5.500,00 | 5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` |

## El resultado

Débitos 239.000.750,00 · créditos 238.995.250,00 · diferencia 5.500,00.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Las que salen de los datos: ventas 4135, compras 5135/5145/5195, IVA 2408
- ¿Qué cuentas se concilian contra auxiliar y cuáles son puente? → 1305, 2205 y 2905 (con auxiliar en el periodo); puente: 2905
- ¿El checklist está aprobado? → No: se usa el de la organización y queda sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre? → Gerencia financiera (no hay un nombre en los documentos)
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → No: sesión sin interfaz, no se escribe dentro de los documentos

## Fuentes

- `2026-09/10-contabilidad/balance-comprobacion.xlsx`
- `2026-09/10-contabilidad/libro-mayor.csv`

La corrida quedó registrada como `2026-10-06-ledger-check-1`, con la salida en `estado-finanzas/…/corridas/salida-ledger-check.md`.