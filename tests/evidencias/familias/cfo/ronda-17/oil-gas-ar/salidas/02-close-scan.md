# /criterio-finance:close-scan 

**Inventario:** es el primer inventario de la carpeta, así que los 63 archivos salen como nuevos; ninguno cambió, se borró ni está fuera de su lugar. No hay nada que mover.
**Documentos escritos:** el correo del estado del cierre ya está en la ficha («en curso», Sofía León, 2026-10-05). Las respuestas R-01 a R-03 en Word son respuestas, no requerimientos, y la lista de requerimientos llegó como tabla, así que no hubo nada que convertir.

63 archivos nuevos y ningún cambiado. 0 señales nuevas respecto de la corrida anterior (finance-setup del 2026-10-06): son las mismas 7.

# Qué cambió en el cierre · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: el mayor suma débitos 0,00 y créditos 0,00; el balance dice 17.500,00 y 0,00 | -17.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 · `2026-09/10-contabilidad/libro-mayor.xlsx` |
| 2 | El saldo de una cuenta en el mayor no es el del balance de comprobación (`ledger_vs_trial_balance`) | cuenta 5305: saldo inicial más movimientos no da el saldo final (17.500,00) | 17.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` fila 15 |
| 3 | Los débitos y los créditos del balance de comprobación no suman lo mismo (`trial_balance_unbalanced`) | débitos 816.351.550,00 y créditos 816.334.050,00: diferencia 17.500,00 | 17.500,00 | — | — | `2026-09/10-contabilidad/balance-comprobacion.csv` |
| 4 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.xlsx` fila 3 |
| 5 | Un registro que la necesita no tiene factura electrónica que lo soporte (`recorded_without_einvoice`) | documento 00002-00000202 en las cuentas de compras por 11.882.500,00 sin factura electrónica en recibidas/ | 11.882.500,00 | — | — | `2026-09/10-contabilidad/libro-mayor.xlsx` fila 56 · `2026-09/10-contabilidad/libro-mayor.xlsx` fila 57 |
| 6 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-17301: nota débito sin registrar del 2026-09-30 por -1.400.000,00 (sin referencia) | -1.400.000,00 | — | 0 | `2026-09/20-bancos/andino-17301/extracto.csv` fila 17 |
| 7 | Un requerimiento del auditor no tiene respuesta con soporte (`audit_request_unanswered`) | R-05 · Contratos de los proveedores principales: vencido, venció el 2026-10-02 | — | Jorge Vela | 4 | `2026-09/50-auditoria/requerimientos/pbc-2026-09.csv` fila 6 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/30717331598-operadora-de-vaca-muerta-sintetica (única candidata)
- Entidad, identificación fiscal, país y moneda → Operadora de Vaca Muerta Sintética · CUIT 30717331598 · Argentina · ARS (de la carpeta y del CUIT y MonId PES de las facturas)
- Marco contable → No sé: ningún documento lo declara; en Argentina la entidad elige entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Qué periodo se está cerrando? → 2026-09, el último con 10-contabilidad/
- Cuentas que cruzan las facturas → Ventas 4135; compras 5135, 5145, 5195; IVA generado y descontable 2408 (las que sostienen las facturas del periodo)
- Cuentas que se concilian contra auxiliar y cuentas bancarias → 1305 y 2205; bancos andino-17301 y pacifico-17302
- Checklist → El de la organización: 00-referencia/checklist-cierre.xlsx
- Quién aprueba el cierre y festivos → Sofía León (C-09 del checklist); festivos: ninguno a mano
- Dónde se guarda el estado → estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `00-referencia/checklist-cierre.xlsx`
- `2026-09/10-contabilidad/balance-comprobacion.csv`
- `2026-09/10-contabilidad/libro-mayor.xlsx`
- `2026-09/20-bancos/andino-17301/extracto.csv`
- `2026-09/50-auditoria/requerimientos/pbc-2026-09.csv`