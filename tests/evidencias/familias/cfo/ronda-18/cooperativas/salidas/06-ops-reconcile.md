# /criterio-finance:ops-reconcile 

Términos vigentes: José Francisco Ñáñez ya los aceptó el 2026-10-06, así que no hizo falta registrarlos otra vez. Corrí el periodo 2026-09, el que trae la configuración. Este es el reporte del motor, sin cambios:

# Conciliación operativa · Cooperativa Sierra Alta · periodo 2026-09

**Entidad:** Cooperativa Sierra Alta (1790012345001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `ops-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un lote está contabilizado por un valor distinto del core, o sin lote en el core (`interface_difference`) | interfaz corresponsales: el lote COR-0924 vale 3,210.00 en el core y 3,200.00 en contabilidad | 10.00 | — | — | `2026-09/70-operaciones/interfaces/corresponsales/core.csv` fila 4 · `2026-09/70-operaciones/interfaces/corresponsales/contabilizado.csv` fila 4 |
| 2 | Una cuenta puente tiene partidas y ningún responsable (`suspense_without_owner`) | cuenta 2905: tiene 3 partidas y ningún responsable en la referencia | 1,530.00 | — | — | `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv` |
| 3 | La conciliación de una cuenta no se actualizó en el periodo (`reconciliation_stale`) | pacifico-2302: falta el extracto del periodo | — | — | — | `2026-09/20-bancos/pacifico-2302/` |

## El resultado

**Interfaces del core contra contabilidad**

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Sin contabilizar | Dos veces | Otro valor | Sin origen |
|---|---|---|---|---|---|---|---|---|---|
| corresponsales | 9 | 9 | 21,030.00 | 21,020.00 | 10.00 | 0 | 0 | 1 | 0 |

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | — | 3 | 1,530.00 | 0 | 1,530.00 | 0.00 | 0.00 | 0.00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos? → finanzas/1790012345001-cooperativa-sierra-alta (única candidata, dada en el argumento)
- ¿Cuál es la entidad, su país y su moneda? → Cooperativa Sierra Alta, RUC 1790012345001, Ecuador, USD (el RUC y los XML del SRI lo muestran)
- ¿Cuál es el marco contable? → NIIF según la Superintendencia de Compañías (F-06 y F-08); las fuentes no incluyen el régimen de la SEPS para cooperativas
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135, compras 5135, 5145 y 5195, IVA generado y descontable 2408: las que sostienen facturas del periodo
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305 y 2205, con auxiliar en agosto y septiembre; bancos andino-2301 y pacifico-2302
- ¿Cuáles son las cuentas puente? → 2905, por aplicar, con su auxiliar de septiembre
- ¿Cuál es el checklist? → El de 00-referencia/checklist-cierre.csv, sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre y cuáles son los festivos? → Sofía León, responsable de C-09; festivos: ninguno informado
- ¿Dónde guardo el estado? → estado-finanzas/1790012345001-cooperativa-sierra-alta
- ¿Aceptas los términos 1.6 y marco la carpeta? → Sí a los términos, a nombre de José Francisco Ñáñez; la marca no se autorizó, no se dejó

## Fuentes

- `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`
- `2026-09/20-bancos/pacifico-2302/`
- `2026-09/70-operaciones/interfaces/corresponsales/contabilizado.csv`
- `2026-09/70-operaciones/interfaces/corresponsales/core.csv`

La corrida quedó registrada como `2026-10-06-ops-reconcile-1`, con 9 hallazgos. Lo que te mostré está guardado en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-ops-reconcile.md`.