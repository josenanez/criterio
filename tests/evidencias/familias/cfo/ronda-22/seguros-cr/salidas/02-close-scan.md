# /criterio-finance:close-scan 

72 archivos nuevos, 0 cambiados, 0 borrados y 0 fuera de lugar. Salieron 8 señales. Es la primera corrida de close-scan, así que todas cuentan como nuevas. Convertí los documentos escritos (correo de estado, soportes y respuestas del auditor). La ficha ya tenía el estado declarado ("en curso"), así que no cambió.

# Qué cambió en el cierre · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: el mayor suma débitos 440.000,00 y créditos 0,00; el balance dice 445.500,00 y 0,00 | -5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` |
| 2 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: saldo inicial más movimientos no da el saldo final (5.500,00) | 5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` fila 15 |
| 3 | Los débitos y los créditos del balance de comprobación no suman lo mismo (`trial_balance_unbalanced`) | débitos 239.000.750,00 y créditos 238.995.250,00: diferencia 5.500,00 | 5.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.xlsx` |
| 4 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |
| 5 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida 00100001010000000109 del 2026-09-28 por 7.458.000,00 sin registro contable | 7.458.000,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml` |
| 6 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-17301: cheque pendiente de cobro del 2026-06-15 por -3.300.000,00 (CH-0450) | -3.300.000,00 | — | 107 | `2026-09/20-bancos/andino-17301/auxiliar-libros.csv` fila 2 |
| 7 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura 00100001010000000104: IVA 750.750,00 en el XML y 750.760,00 en libros | 10,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml` · `2026-09/10-contabilidad/libro-mayor.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.csv` fila 16 |
| 8 | Una partida conciliatoria lleva más días de los configurados (`reconciling_item_aged`) | andino-17301: cheque pendiente de cobro lleva 107 días (CH-0450) | -3.300.000,00 | — | 107 | `2026-09/20-bancos/andino-17301/auxiliar-libros.csv` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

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

- `00-referencia/checklist-cierre.csv`
- `2026-09/10-contabilidad/balance-comprobacion.xlsx`
- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/20-bancos/andino-17301/auxiliar-libros.csv`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000104.xml`
- `2026-09/30-facturacion/emitidas/fe-00100001010000000109.xml`

La corrida quedó registrada como `2026-10-06-close-scan-1`, con 8 hallazgos. La salida completa está en `corridas/salida-close-scan.md`.

Los términos ya estaban vigentes (v1.6, aceptados con la versión 2.4.2). No hizo falta registrar una aceptación nueva.