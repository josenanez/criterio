# /criterio-finance:ledger-check 

El cuadre de 2026-09 no cierra: los débitos y los créditos del balance de comprobación difieren en 4.500,00, y la causa está en la cuenta 5305. Los términos estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). El periodo, 2026-09, es el que trae la configuración.

# Cuadre del balance y el mayor · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `ledger-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: el mayor suma débitos 360.000,00 y créditos 0,00; el balance dice 364.500,00 y 0,00 | -4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` |
| 2 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: saldo inicial más movimientos no da el saldo final (4.500,00) | 4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 |
| 3 | Los débitos y los créditos del balance de comprobación no suman lo mismo (`trial_balance_unbalanced`) | débitos 213.891.868,00 y créditos 213.887.368,00: diferencia 4.500,00 | 4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` |

## El resultado

Débitos 213.891.868,00 · créditos 213.887.368,00 · diferencia 4.500,00.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica (única candidata)
- ¿Nombre, identificación fiscal, país y moneda de la entidad? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341, Costa Rica, CRC
- ¿Qué marco contable aplica? → NIIF para las PYMES o NIIF completas (F-36); ningún documento dice cuál: a confirmar
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305 y 2205; andino-16701 y pacifico-16702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09); festivos: no se tienen a mano
- ¿Dónde se guarda el estado? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `2026-09/10-contabilidad/balance-comprobacion.csv`
- `2026-09/10-contabilidad/libro-mayor.csv`

La salida quedó en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/corridas/salida-ledger-check.md`. La corrida quedó registrada con el id `2026-10-06-ledger-check-1`.

Clara no registra asientos ni los corrige. Alguien de Contabilidad tiene que revisar la cuenta 5305.