# /criterio-finance:ops-reconcile 

Los términos (v1.6) están vigentes y los aceptó José Francisco Ñáñez el 2026-10-06. Usé el período 2026-09 de la configuración.

# Conciliación operativa · Banco Andino · periodo 2026-09

**Lo que hay que atender**

| # | Señal | Qué | Monto | Responsable | Días |
|---|---|---|---|---|---|
| 1 | Lote contabilizado más de una vez (`interface_double_posted`) | ACH: el lote ACH-0928 está contabilizado 2 veces | 1.890.000,00 | — | — |
| 2 | Lote del core sin contabilizar (`interface_unposted`) | ACH: el lote ACH-0925 del core no está contabilizado | 1.630.000,00 | — | — |
| 3 | Partida de cuenta puente más vieja que el plazo (`suspense_item_aged`) | Cuenta 2905: consignación sin identificar del 2026-07-14 | 330.000,00 | Marta Ríos | 78 |

**Interfaces del core contra contabilidad**

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Sin contabilizar | Dos veces | Otro valor | Sin origen |
|---|---|---|---|---|---|---|---|---|---|
| ach | 9 | 8 | 17.120.000,00 | 17.380.000,00 | -260.000,00 | 1 | 1 | 0 | 0 |
| cajeros | 9 | 9 | 22.120.000,00 | 22.120.000,00 | 0,00 | 0 | 0 | 0 | 0 |

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | Marta Ríos | 4 | 1.330.000,00 | 1 | 1.000.000,00 | 0,00 | 330.000,00 | 0,00 |

**Lo que no se pudo procesar:** todo lo que llegó se procesó.

**Fuentes:**
- `2026-09/70-operaciones/interfaces/ach/core.csv`
- `2026-09/70-operaciones/interfaces/ach/contabilizado.csv`
- `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`

El reporte quedó en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-ops-reconcile.md`. Lo que mostré (la nota de términos más el reporte completo) quedó en `corridas/salida-ops-reconcile.md`. La corrida se registró como `2026-10-06-ops-reconcile-1`.

Aquí resumí la tabla de señales y quité las columnas de citas (archivo y fila). El reporte completo las conserva. También omití la sección "Las preguntas que hizo", que está en el archivo.