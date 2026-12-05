# /criterio-finance:acquirer-check 

Un adquirente revisado (redpagos) en 2026-09: un lote sin liquidar, un neto distinto y una comisión sobre la tarifa. La cuenta 2205 aparece sin auxiliar del periodo.

# Liquidaciones de adquirentes · Almacenes Caribe · periodo 2026-09

**Entidad:** Almacenes Caribe (900765432) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `acquirer-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una venta con tarjeta o por pasarela no tiene liquidación después del plazo (`sale_unsettled`) | adquirente redpagos: el lote V-0928 del 2026-09-28 por 1.464.000,00 no tiene liquidación después de 8 días | 1.464.000,00 | — | 8 | `2026-09/70-operaciones/adquirentes/redpagos/ventas.csv` fila 12 |
| 2 | La comisión del adquirente pasa la tarifa pactada (`fee_over_rate`) | adquirente redpagos: el lote V-0922 cobra 2.60 % de comisión y la tarifa pactada es 2.00 % | 34.080,00 | — | — | `2026-09/70-operaciones/adquirentes/redpagos/liquidacion.csv` fila 6 · `00-referencia/tarifas-adquirentes.csv` fila 2 |
| 3 | El neto liquidado no es el bruto menos comisión, retención y contracargo (`settlement_short`) | adquirente redpagos: el lote V-0920 liquida 1.486.208,00 y debía ser 1.502.208,00 (bruto 1.536.000,00 menos 33.792,00) | 16.000,00 | — | — | `2026-09/70-operaciones/adquirentes/redpagos/liquidacion.csv` fila 4 |
| 4 | La conciliación de una cuenta no se actualizó en el periodo (`reconciliation_stale`) | cuenta 2205: no hay auxiliar del periodo para conciliarla | — | — | — | `2026-09/10-contabilidad/auxiliares/` |

## El resultado

| Adquirente | Vendido | Neto liquidado | Comisión | Tarifa pactada | Sin liquidar | Neto distinto | Sobre la tarifa |
|---|---|---|---|---|---|---|---|
| redpagos | 55.608.000,00 | 52.891.392,00 | 1.020.032,00 | 2,00 % | 1 | 1 | 1 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta raíz? → finanzas/900765432-almacenes-caribe (única candidata)
- ¿Entidad, país y moneda? → Almacenes Caribe, NIT 900765432, Colombia, COP
- ¿Cuál es el marco contable? → grupo 1 (Decreto 2420 de 2015, F-05), por omisión: ningún documento lo declara; por confirmar
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → ventas 4135; IVA generado 2408; compras 5135, 5145, 5195; IVA descontable 2408
- ¿Qué cuentas se concilian contra auxiliar y qué bancos se esperan? → 1305, 2205, 2905; andino-3701, pacifico-3702
- ¿Qué checklist se usa? → 00-referencia/checklist-cierre.csv, de la organización; sin aprobación confirmada
- ¿Quién aprueba el cierre? → Sofía León
- ¿Dónde se guarda el estado? → estado-finanzas/900765432-almacenes-caribe
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → No: nadie la autorizó

## Fuentes

- `00-referencia/tarifas-adquirentes.csv`
- `2026-09/10-contabilidad/auxiliares/`
- `2026-09/70-operaciones/adquirentes/redpagos/liquidacion.csv`
- `2026-09/70-operaciones/adquirentes/redpagos/ventas.csv`

Corrida registrada: `2026-10-06-acquirer-check-1`.