# /criterio-finance:bank-reconcile 

Los términos 1.6 están vigentes y quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-06. Corrí la conciliación del periodo 2026-09 con `--today 2026-10-06`. Las dos cuentas quedan con diferencia sin explicar en 0,00, pero andino-17301 tiene una partida abierta.

# Conciliación bancaria · Operadora de Vaca Muerta Sintética · periodo 2026-09

Fecha de corte 2026-09-30. Aprueba Sofía León.

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `bank_unreconciled` | andino-17301: nota débito sin registrar del 2026-09-30, sin referencia | -1.400.000,00 | `2026-09/20-bancos/andino-17301/extracto.csv` fila 17 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-17301 | 16.717.750,00 | 0,00 | 0,00 | 0,00 | -1.400.000,00 | 18.117.750,00 | 0,00 |
| pacifico-17302 | 105.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 105.000.000,00 | 0,00 |

La partida abierta de andino-17301 tiene 0 días de antigüedad, es decir, está en el tramo 0-30.

Todo lo que llegó se procesó. Las preguntas de la configuración quedaron respondidas desde los documentos. El único archivo fuente es `2026-09/20-bancos/andino-17301/extracto.csv`.

La salida quedó en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-bank-reconcile.md`. La corrida quedó registrada como `2026-10-06-bank-reconcile-1`.