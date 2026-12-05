# /criterio-finance:ops-reconcile 

Los términos están vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06). Corrí `ops-reconcile` para 2026-09 con `--today 2026-10-06`.

Se cruzó una sola interfaz, corresponsales, con un lote con diferencia. Además, dos cuentas no tienen documento del periodo y no se pudieron conciliar.

El reporte del motor, tal cual:

# Conciliación operativa · Cooperativa Sierra Alta · periodo 2026-09

**Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `interface_difference` | Corresponsales: el lote COR-0924 vale 3,210.00 en el core y 3,200.00 en contabilidad | 10.00 | `2026-09/70-operaciones/interfaces/corresponsales/core.csv` fila 4 · `contabilizado.csv` fila 4 |
| 2 | `reconciliation_stale` | pacifico-2302: falta el extracto del periodo | — | `2026-09/20-bancos/pacifico-2302/` |
| 3 | `reconciliation_stale` | Cuenta 2905-por-aplicar: no hay auxiliar del periodo de la cuenta puente | — | `2026-09/10-contabilidad/auxiliares/` |

## El resultado

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Sin contabilizar | Dos veces | Otro valor | Sin origen |
|---|---|---|---|---|---|---|---|---|---|
| corresponsales | 9 | 9 | 21,030.00 | 21,020.00 | 10.00 | 0 | 0 | 1 | 0 |

Todo lo que llegó se procesó. Como falta el auxiliar de 2905-por-aplicar, no hay partidas puente que ordenar por antigüedad ni responsable asignado.

El reporte completo, con las preguntas que hizo y las fuentes, está en `reporte-ops-reconcile.md`. La salida que te mostré quedó en `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-ops-reconcile.md`, y la corrida quedó registrada como `2026-10-06-ops-reconcile-1`.