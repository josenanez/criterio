# /criterio-finance:close-scan 

Inventario: 64 archivos aparecen como nuevos (el setup no dejó una huella base), ninguno cambió ni se borró, y no hay nada fuera de lugar. La declaración del correo de Sofía León («en curso», 2026-10-05) ya estaba en la ficha, así que no hubo nada más que extraer.

Términos vigentes, aceptados por José Francisco Ñáñez el 2026-10-06. Sigue en curso, según el correo de Sofía León, y quedan 8 señales abiertas: las mismas del setup.

64 archivos nuevos, 0 cambiados; 0 señales nuevas respecto de la corrida anterior.

# Qué cambió en el cierre · Generadora Eólica de Guanacaste (sintética) · periodo 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: el mayor suma débitos 360.000,00 y créditos 0,00; el balance dice 364.500,00 y 0,00 | -4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` |
| 2 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: saldo inicial más movimientos no da el saldo final (4.500,00) | 4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 |
| 3 | Los débitos y los créditos del balance de comprobación no suman lo mismo (`trial_balance_unbalanced`) | débitos 213.891.868,00 y créditos 213.887.368,00: diferencia 4.500,00 | 4.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` |
| 4 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |
| 5 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida 00100001010000000109 del 2026-09-28 por 8.898.750,00 sin registro contable | 8.898.750,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml` |
| 6 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-16701: cheque pendiente de cobro del 2026-06-15 por -2.700.000,00 (CH-0450) | -2.700.000,00 | — | 107 | `2026-09/20-bancos/andino-16701/auxiliar-libros.csv` fila 2 |
| 7 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura 00100001010000000104: IVA 1.140.750,00 en el XML y 1.140.760,00 en libros | 10,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml` · `2026-09/10-contabilidad/libro-mayor.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` fila 16 |
| 8 | Una partida conciliatoria lleva más días de los configurados (`reconciling_item_aged`) | andino-16701: cheque pendiente de cobro lleva 107 días (CH-0450) | -2.700.000,00 | — | 107 | `2026-09/20-bancos/andino-16701/auxiliar-libros.csv` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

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

- `00-referencia/checklist-cierre.csv`
- `2026-09/10-contabilidad/balance-comprobacion.csv`
- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/20-bancos/andino-16701/auxiliar-libros.csv`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml`