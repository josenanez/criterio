# /criterio-finance:close-scan 

**Inventario:** 66 archivos nuevos, 0 cambiados, 0 borrados y 0 fuera de su lugar. Todos figuran como nuevos porque este es el primer inventario de la carpeta; finance-setup no dejó uno con el que comparar.
**Documentos escritos:** el correo `2026-09/40-soportes/correo-estado-del-cierre.md` (Sofía León, 2026-10-05, «cerrado») ya estaba en la ficha. R-01 a R-03 son respuestas a requerimientos que ya están en `pbc-2026-09.csv`, así que no hay que extraer nada.
66 archivos nuevos o cambiados y 0 señales nuevas: son las mismas 5 de la corrida de finance-setup.

# Qué cambió en el cierre · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una tarea figura cumplida y ningún documento la sostiene (`close_task_done_without_evidence`) | C-02 · Conciliar cada cuenta bancaria: figura cumplida y no hay soporte en 2026-09/40-soportes/ que empiece por C-02 | — | Andrés Paz | — | `00-referencia/checklist-cierre.csv` fila 3 |
| 2 | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica (`declared_close_vs_evidence`) | el cierre se reporta cerrado (2026-09/40-soportes/correo-estado-del-cierre.md, 2026-10-05) y hay 4 señales abiertas que ese estado no explica | — | — | — | `2026-09/40-soportes/correo-estado-del-cierre.md` |
| 3 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-17901: consignación en tránsito del 2026-09-30 por 25,075.00 (F001-00000107) | 25,075.00 | — | 0 | `2026-09/20-bancos/andino-17901/auxiliar-libros.csv` fila 17 |
| 4 | El mismo CUFE o la misma clave de acceso aparece registrado dos veces (`einvoice_duplicate`) | el mismo RUC, tipo, serie y número aparece en 2 archivos (F001-00000102) | 16,225.00 | — | — | `2026-09/30-facturacion/emitidas/fe-F001-00000102-reenviada.xml` · `2026-09/30-facturacion/emitidas/fe-F001-00000102.xml` |
| 5 | El valor o el impuesto del XML no es el del registro (`einvoice_amount_mismatch`) | factura F001-00000104: IGV 7,875.00 en el XML y 7,885.00 en libros | 10.00 | — | — | `2026-09/30-facturacion/emitidas/fe-F001-00000104.xml` · `2026-09/10-contabilidad/libro-mayor.xlsx` fila 15 · `2026-09/10-contabilidad/libro-mayor.xlsx` fila 16 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → La única candidata: finanzas/20770000018-gas-natural-del-cusco-sintetica
- ¿Cuál es la entidad? → Gas Natural del Cusco (sintética), RUC 20770000018, Perú, PEN
- ¿Cuál es el marco contable? → NIIF, versión 2024 oficializada por el Consejo Normativo de Contabilidad (Res. 002-2024-EF/30, F-15); ningún documento de la carpeta lo dice, se tomó la respuesta sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IGV generado y descontable 2408, las que sostienen las facturas del periodo
- ¿Qué cuentas se concilian y qué cuentas bancarias se esperan? → 1305 y 2205, con auxiliar en 2026-08 y 2026-09; bancos andino-17901 y pacifico-17902
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé
- ¿Dónde se guarda el estado? → estado-finanzas/20770000018
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, versión de términos 1.6, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí

## Fuentes

- `00-referencia/checklist-cierre.csv`
- `2026-09/10-contabilidad/libro-mayor.xlsx`
- `2026-09/20-bancos/andino-17901/auxiliar-libros.csv`
- `2026-09/30-facturacion/emitidas/fe-F001-00000102-reenviada.xml`
- `2026-09/30-facturacion/emitidas/fe-F001-00000102.xml`
- `2026-09/30-facturacion/emitidas/fe-F001-00000104.xml`
- `2026-09/40-soportes/correo-estado-del-cierre.md`

---

La corrida quedó registrada como `2026-10-06-close-scan-1`. Este texto completo está en `estado-finanzas/20770000018/corridas/salida-close-scan.md`.