# /criterio-finance:close-scan 

El barrido de septiembre de 2026 de Constructora del Paraná terminó sin señales nuevas. Siguen abiertas las mismas 6 señales que dejó la configuración inicial, y no hubo que responder ninguna pregunta.

Los términos están vigentes (aceptados por José Francisco Ñáñez el 2026-10-06). Es el primer inventario de esta carpeta, así que los 64 archivos cuentan como nuevos. Ninguno cambió, ninguno se borró y ninguno está fuera de su lugar.

Solo había un documento escrito que extraer: el correo del 2026-10-05, que declara el cierre «en curso». La ficha ya tenía esa declaración. Las respuestas R-01, R-02 y R-03 corresponden a requerimientos de la tabla del auditor, así que no había nada más que extraer.

**64 archivos nuevos y 0 cambiados; 0 señales nuevas respecto de la corrida anterior (finance-setup): siguen las mismas 6.**

# Qué cambió en el cierre · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `close-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo CUFE o la misma clave de acceso aparece registrado dos veces (`einvoice_duplicate`) | el mismo CAE aparece en 2 archivos (00001-00000102) | 12.856.250,00 | — | — | `2026-09/30-facturacion/emitidas/fe-00001-00000102-reenviada.xml` · `2026-09/30-facturacion/emitidas/fe-00001-00000102.xml` |
| 2 | Un registro que la necesita no tiene factura electrónica que lo soporte (`recorded_without_einvoice`) | documento 00002-00000202 en las cuentas de compras por 8.487.500,00 sin factura electrónica en recibidas/ | 8.487.500,00 | — | — | `2026-09/10-contabilidad/libro-mayor.csv` fila 56 · `2026-09/10-contabilidad/libro-mayor.csv` fila 57 |
| 3 | Hay movimientos del extracto sin su registro, o registros sin su movimiento (`bank_unreconciled`) | andino-15701: cheque pendiente de cobro del 2026-06-15 por -7.500.000,00 (CH-0450) | -7.500.000,00 | — | 107 | `2026-09/20-bancos/andino-15701/auxiliar-libros.csv` fila 2 |
| 4 | Un requerimiento del auditor no tiene respuesta con soporte (`audit_request_unanswered`) | R-05 · Contratos de los proveedores principales: vencido, venció el 2026-10-02 | — | Jorge Vela | 4 | `2026-09/50-auditoria/requerimientos/pbc-2026-09.xlsx` fila 6 |
| 5 | Una tarea del checklist pasó su fecha y no tiene evidencia (`close_task_overdue`) | C-05 · Registrar provisiones y causaciones: venció el 2026-10-05 y no tiene evidencia | — | Jorge Vela | 1 | `00-referencia/checklist-cierre.xlsx` fila 6 |
| 6 | Una partida conciliatoria lleva más días de los configurados (`reconciling_item_aged`) | andino-15701: cheque pendiente de cobro lleva 107 días (CH-0450) | -7.500.000,00 | — | 107 | `2026-09/20-bancos/andino-15701/auxiliar-libros.csv` fila 2 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/30715660438-constructora-del-parana-sintetica (única candidata)
- ¿Cuál es la entidad, su identificación, país y moneda? → Constructora del Paraná (sintética), CUIT 30715660438, Argentina, ARS
- ¿Qué marco contable aplica la entidad? → No sé: no consta en los documentos; por confirmar entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; andino-15701 y pacifico-15702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09); festivos: no los tiene a mano
- ¿Dónde se guarda el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `00-referencia/checklist-cierre.xlsx`
- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/20-bancos/andino-15701/auxiliar-libros.csv`
- `2026-09/30-facturacion/emitidas/fe-00001-00000102-reenviada.xml`
- `2026-09/30-facturacion/emitidas/fe-00001-00000102.xml`
- `2026-09/50-auditoria/requerimientos/pbc-2026-09.xlsx`

---

Corrida registrada como `2026-10-06-close-scan-1`. La salida quedó en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-close-scan.md`.