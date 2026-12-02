# /criterio-finance:close-scan 

No problems this period: the sweep found no new signals. The same 5 open signals from the setup run are still there, and the September close is reported as closed even though they are open.

**The inventory:** 65 new files, none changed, none deleted, and nothing out of place or unreadable, so nothing needs to move. Everything shows as new because this is the first inventory that saved a fingerprint (hash) of each file.

**Written documents:** there are only two kinds:
- the close email, which is already in the record ("cerrado", Sofía León, 2026-10-05);
- the auditor responses R-01 to R-03.

None of them carries an audit request outside the `pbc-2026-09.xlsx` table, so the record (`ficha.json`) didn't change.

**Compared with the previous run:** 65 new or changed files and 0 new signals compared with the finance-setup run of 2026-10-06.

# Qué cambió en el cierre · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |
| 2 | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica (`declared_close_vs_evidence`) | el cierre se reporta cerrado (2026-09/40-soportes/correo-estado-del-cierre.md, 2026-10-05) y hay 4 señales abiertas que ese estado no explica | — | — | — | `2026-09/40-soportes/correo-estado-del-cierre.md` |
| 3 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida A1F0151AB-1000109 del 2026-09-28 por 32,760.00 sin registro contable | 32,760.00 | — | — | `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000109.xml` |
| 4 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-15101: nota débito sin registrar del 2026-09-30 por -3,600.00 (sin referencia) | -3,600.00 | — | 0 | `2026-09/20-bancos/andino-15101/extracto.csv` fila 17 |
| 5 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura A1F0151AB-1000104: IVA 6,480.00 en el XML y 6,490.00 en libros | 10.00 | — | — | `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000104.xml` · `2026-09/10-contabilidad/libro-mayor.xlsx` fila 15 · `2026-09/10-contabilidad/libro-mayor.xlsx` fila 16 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos (sin respuesta; se tomó la sugerida)
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ (del nombre de la carpeta y del NITEmisor de la FEL)
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33); sin respuesta, se tomó la sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó

## Fuentes

- `00-referencia/checklist-cierre.csv`
- `2026-09/10-contabilidad/libro-mayor.xlsx`
- `2026-09/20-bancos/andino-15101/extracto.csv`
- `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000104.xml`
- `2026-09/30-facturacion/emitidas/fe-A1F0151AB-1000109.xml`
- `2026-09/40-soportes/correo-estado-del-cierre.md`

---

The run is registered as `2026-10-06-close-scan-1`, with 5 findings. What's shown above is saved in `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos/corridas/salida-close-scan.md`.