# /criterio-finance:ops-reconcile 

**Antes del reporte:** la configuración no tenía `accounts.suspense` y nadie podía responder. Registré la cuenta 2905 como puente porque su auxiliar (`2905-por-aplicar.csv`) trae consignaciones sin identificar y `responsables-cuentas.csv` le asigna un responsable. Esa decisión la deduje de los documentos y la persona debe confirmarla. Los términos estaban vigentes, aceptados el 2026-10-06.

# Conciliación operativa · Banco Ribera · periodo 2026-09

**Entidad:** Banco Ribera (20710000019) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto |
|---|---|---|---|
| 1 | Lote contabilizado más de una vez (`interface_double_posted`) | ACH: el lote ACH-0927 está contabilizado 2 veces por 7,400.00 | 7,400.00 |
| 2 | Lote por valor distinto o sin lote en el core (`interface_difference`) | ACH: el lote ACH-0999 está contabilizado (1,000.00) y no viene del core | -1,000.00 |

Las citas están en `ach/core.csv` fila 7 y en `ach/contabilizado.csv` filas 7, 11 y 12.

## El resultado

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Dos veces | Sin origen |
|---|---|---|---|---|---|---|---|
| ach | 9 | 10 | 72,080.00 | 80,480.00 | -8,400.00 | 1 | 1 |
| cajeros | 9 | 9 | 64,600.00 | 64,600.00 | 0.00 | 0 | 0 |

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | Marta Ríos | 3 | 3,120.00 | 0 | 3,120.00 | 0.00 | 0.00 | 0.00 |

Todo lo que llegó se procesó. El reporte completo, con las preguntas que hizo el motor y las fuentes, está en `estado-finanzas/20710000019-banco-ribera/cierre/2026-09/reporte-ops-reconcile.md`.

La corrida quedó registrada como `2026-10-06-ops-reconcile-1`, con la salida completa guardada en `estado-finanzas/20710000019-banco-ribera/corridas/salida-ops-reconcile.md`.