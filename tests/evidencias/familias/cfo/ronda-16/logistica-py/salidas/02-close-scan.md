# /criterio-finance:close-scan 

No había una huella anterior guardada, así que el inventario cuenta como nuevos los 66 archivos de la carpeta. No hay archivos cambiados, borrados ni fuera de su lugar. Los dos documentos escritos ya estaban en la ficha desde el setup y coinciden con su texto: el correo del estado del cierre y la carta del auditor con R-09. Paraguay usa SIFEN, así que el motor procesó los XML directamente.

**66 archivos nuevos y 0 cambiados; 0 señales nuevas respecto de la corrida anterior (finance-setup), que tenía las mismas 5.**

# Qué cambió en el cierre · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El cierre se reporta como cerrado y hay señales abiertas que ese estado no explica (`declared_close_vs_evidence`) | el cierre se reporta cerrado (2026-09/40-soportes/correo-estado-del-cierre.md, 2026-10-05) y hay 4 señales abiertas que ese estado no explica | — | — | — | `2026-09/40-soportes/correo-estado-del-cierre.md` |
| 2 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-16301: consignación en tránsito del 2026-09-30 por 49.500.000,00 (001-001-0000107) | 49.500.000,00 | — | 0 | `2026-09/20-bancos/andino-16301/auxiliar-libros.xlsx` fila 16 |
| 3 | Una factura electrónica emitida o recibida no tiene registro contable (`einvoice_not_recorded`) | factura emitida 001-001-0000109 del 2026-09-28 por 36.300.000,00 sin registro contable | 36.300.000,00 | — | — | `2026-09/30-facturacion/emitidas/fe-001-001-0000109.xml` |
| 4 | Una factura recibida cae fuera de su autorización: en Honduras, fuera de su rango autorizado o emitida después de su fecha límite, y no sustenta el crédito fiscal del ISV; en Paraguay, emitida antes de la vigencia de su timbrado, y SIFEN la rechaza (`invoice_outside_authorization`) | factura recibida 002-001-0000201 del 88163301: se emitió el 2026-09-07, antes del inicio de la vigencia de su timbrado 53020950, el 2026-09-10 (validación 1103) | 25.608.000,00 | — | — | `2026-09/30-facturacion/recibidas/fr-002-001-0000201.xml` |
| 5 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-16301: nota débito sin registrar del 2026-09-30 por -4.800.000,00 (sin referencia) | -4.800.000,00 | — | 0 | `2026-09/20-bancos/andino-16301/extracto.xlsx` fila 16 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos de la entidad? → finanzas/88845274-8-transportes-del-chaco-sinteticos (la única candidata: tiene 00-referencia/ y 9 periodos)
- ¿Cuál es la entidad: nombre, identificación fiscal, país y moneda? → Transportes del Chaco (sintéticos), RUC 88845274-8, Paraguay, PYG (del nombre de la carpeta y del RUC emisor de las facturas emitidas)
- ¿Qué marco contable aplica la entidad? → Normas nacionales del Consejo de Contadores Públicos del Paraguay, para una entidad que no es financiera ni cotiza (FUENTES F-42)
- ¿Cuál es el periodo que se está cerrando? → 2026-09 (el último con 10-contabilidad/)
- ¿Qué cuentas cruzan las facturas? → Ventas 4135 (9 facturas), compras 5135 (3), 5145 (2) y 5195 (2), IVA generado 2408 (9) e IVA descontable 2408 (7), según el mayor
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan cada mes? → 1305 clientes y 2205 proveedores (con auxiliar en 2026-08 y 2026-09); bancos andino-16301 y pacifico-16302
- ¿Qué checklist del cierre se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos tiene el calendario? → Sofía León (Contraloría, tarea C-09 del checklist); festivos: no sé, ninguno en los documentos
- ¿Dónde guardo el estado? → estado-finanzas/88845274-8-transportes-del-chaco-sinteticos
- ¿Acepta los términos de esta versión? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo el archivo _CRITERIO_FINANZAS.txt en la carpeta? → Sí

## Fuentes

- `2026-09/20-bancos/andino-16301/auxiliar-libros.xlsx`
- `2026-09/20-bancos/andino-16301/extracto.xlsx`
- `2026-09/30-facturacion/emitidas/fe-001-001-0000109.xml`
- `2026-09/30-facturacion/recibidas/fr-002-001-0000201.xml`
- `2026-09/40-soportes/correo-estado-del-cierre.md`

---

La corrida quedó registrada como `2026-10-06-close-scan-1`, y lo que se muestra arriba está guardado en `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos/corridas/salida-close-scan.md`.