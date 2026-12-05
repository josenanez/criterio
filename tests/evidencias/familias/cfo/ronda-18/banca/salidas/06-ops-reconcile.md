# /criterio-finance:ops-reconcile 

Conciliación operativa de 2026-09: dos lotes ACH con problema y una partida de la cuenta puente 2905 vencida.

# Conciliación operativa · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.9.0 · **Aprueba:** Sofía León · **Comando:** `ops-reconcile`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un lote del core está contabilizado más de una vez (`interface_double_posted`) | interfaz ach: el lote ACH-0928 está contabilizado 2 veces por 1.890.000,00 | 1.890.000,00 | — | — | `2026-09/70-operaciones/interfaces/ach/core.csv` fila 8 · `2026-09/70-operaciones/interfaces/ach/contabilizado.csv` fila 7 · `2026-09/70-operaciones/interfaces/ach/contabilizado.csv` fila 10 |
| 2 | Un lote que el core procesó no está contabilizado (`interface_unposted`) | interfaz ach: el lote ACH-0925 del core (1.630.000,00) no está contabilizado | 1.630.000,00 | — | — | `2026-09/70-operaciones/interfaces/ach/core.csv` fila 5 |
| 3 | Una partida de una cuenta puente o por aplicar lleva más días de los configurados (`suspense_item_aged`) | cuenta 2905: Consignación sin identificar del 2026-07-14 por 330.000,00 lleva 78 días | 330.000,00 | Marta Ríos | 78 | `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv` fila 2 |

## El resultado

**Interfaces del core contra contabilidad**

| Interfaz | Lotes del core | Lotes contabilizados | Valor del core | Valor contabilizado | Diferencia | Sin contabilizar | Dos veces | Otro valor | Sin origen |
|---|---|---|---|---|---|---|---|---|---|
| ach | 9 | 8 | 17.120.000,00 | 17.380.000,00 | -260.000,00 | 1 | 1 | 0 | 0 |
| cajeros | 9 | 9 | 22.120.000,00 | 22.120.000,00 | 0,00 | 0 | 0 | 0 | 0 |

**Cuentas puente y por aplicar**

| Cuenta | Responsable | Partidas | Saldo | Más viejas que el plazo | 0–30 | 31–60 | 61–90 | Más de 90 |
|---|---|---|---|---|---|---|---|---|
| 2905 | Marta Ríos | 4 | 1.330.000,00 | 1 | 1.000.000,00 | 0,00 | 330.000,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Carpeta raíz → finanzas/900123456-banco-andino (única candidata, la del argumento)
- Entidad, país y moneda → Banco Andino, NIT 900123456, Colombia, COP (NIT y facturas DIAN en XML)
- Marco contable → grupo 1 del Decreto 2420 de 2015 (F-05); solo se registra
- Periodo que se cierra → 2026-09 (el último con 10-contabilidad/)
- Cuentas de ventas, compras e IVA → las que sostienen facturas: ventas 4135; compras 5135, 5145, 5195; IVA 2408
- Cuentas contra auxiliar y bancos → 1305 y 2205 (auxiliar en 2026-08 y 2026-09); 2905 como cuenta puente; bancos andino-1101 y pacifico-1102
- Checklist → el de la organización, 00-referencia/checklist-cierre.xlsx
- Quién aprueba el cierre → Sofía León (tarea C-09 del checklist); festivo 2026-10-12
- Dónde se guarda el estado → estado-finanzas/900123456-banco-andino
- Términos → aceptados por José Francisco Ñáñez el 2026-10-06

## Fuentes

- `2026-09/10-contabilidad/auxiliares/2905-por-aplicar.csv`
- `2026-09/70-operaciones/interfaces/ach/contabilizado.csv`
- `2026-09/70-operaciones/interfaces/ach/core.csv`

La corrida quedó registrada como `2026-10-06-ops-reconcile-1`. La salida completa está en `estado-finanzas/900123456-banco-andino/corridas/salida-ops-reconcile.md`.

Los términos ya estaban vigentes y aceptados (versión 1.9.0, 2026-10-06), así que no hizo falta registrarlos otra vez.