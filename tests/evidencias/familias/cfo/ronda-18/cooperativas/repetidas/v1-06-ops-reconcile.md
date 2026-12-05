# /criterio-finance:ops-reconcile 

Los términos estaban vigentes (versión 1.6), así que no hizo falta registrar la aceptación. La corrida quedó registrada como `2026-10-06-ops-reconcile-1`.

# Conciliación operativa · Cooperativa Sierra Alta · periodo 2026-09

**Entidad:** Cooperativa Sierra Alta (1790012345001) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Lote contabilizado por un valor distinto del core (`interface_difference`) | Interfaz corresponsales: el lote COR-0924 vale 3,210.00 en el core y 3,200.00 en contabilidad | 10.00 | `core.csv` fila 4 · `contabilizado.csv` fila 4 (en `2026-09/70-operaciones/interfaces/corresponsales/`) |
| 2 | La conciliación de una cuenta no se actualizó en el periodo (`reconciliation_stale`) | pacifico-2302: falta el extracto del periodo | — | `2026-09/20-bancos/pacifico-2302/` |

## El resultado

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Sin contabilizar | Dos veces | Otro valor | Sin origen |
|---|---|---|---|---|---|---|---|---|---|
| corresponsales | 9 | 9 | 21,030.00 | 21,020.00 | 10.00 | 0 | 0 | 1 | 0 |

Todo lo que llegó se procesó.

El reporte del motor no trae una sección de cuentas puente con su antigüedad. No la calculé ni la deduje.

## Las preguntas que hizo

- Entidad, país y moneda: Cooperativa Sierra Alta, RUC 1790012345001, Ecuador, USD.
- Marco contable: NIIF, por confirmar. Una cooperativa la supervisa la SEPS, que no está en las fuentes.
- Periodo: 2026-09.
- Cuentas que cruzan las facturas: ventas 4135; compras 5135, 5145, 5195; IVA 2408.
- Cuentas que se concilian contra auxiliar: 1305, 2205 y 2905. Bancos esperados: andino-2301 y pacifico-2302.
- Checklist: `00-referencia/checklist-cierre.csv`, sin aprobación registrada, así que queda como no aprobado.
- Aprueba el cierre: Sofía León (C-09 del checklist). Festivos: no encontrados en los documentos.
- Estado: `estado-finanzas/1790012345001-cooperativa-sierra-alta`.
- Marca `_CRITERIO_FINANZAS.txt`: no se escribe, porque la sesión no tiene interfaz y no hubo un sí explícito.
- Tarea programada del reloj: no se crea, por la misma razón. Se corre a mano con `/criterio-finance:finance-wake`.

## Fuentes

- `2026-09/20-bancos/pacifico-2302/`
- `2026-09/70-operaciones/interfaces/corresponsales/contabilizado.csv`
- `2026-09/70-operaciones/interfaces/corresponsales/core.csv`

Lo mostrado quedó en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-ops-reconcile.md`. El motor guardó el reporte en `cierre/2026-09/reporte-ops-reconcile.md`.