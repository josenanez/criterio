# /criterio-finance:bank-reconcile 

Concilié las dos cuentas de septiembre 2026. La diferencia sin explicar es 0,00 en ambas, y andino-1101 tiene dos partidas abiertas.

Los términos (versión 1.6) ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-06, así que no hubo que registrarlos de nuevo.

# Conciliación bancaria · Banco Andino · periodo 2026-09

**Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.2.0 · **Aprueba:** Contralor

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | `bank_unreconciled` | andino-1101: cheque pendiente de cobro del 2026-07-20 (CH-0450) | -3.000.000,00 | 72 | `2026-09/20-bancos/andino-1101/auxiliar-libros.csv` fila 2 |
| 2 | `bank_unreconciled` | andino-1101: nota débito sin registrar del 2026-09-30 (sin referencia) | -400.000,00 | 0 | `2026-09/20-bancos/andino-1101/extracto.xlsx` fila 17 |
| 3 | `reconciling_item_aged` | andino-1101: el cheque pendiente de cobro lleva 72 días (CH-0450) | -3.000.000,00 | 72 | `2026-09/20-bancos/andino-1101/auxiliar-libros.csv` fila 2 |

## El resultado

| Cuenta | Saldo según banco | Consignaciones en tránsito | Cheques pendientes | Notas crédito sin registrar | Notas débito sin registrar | Saldo según libros | Diferencia sin explicar |
|---|---|---|---|---|---|---|---|
| andino-1101 | 13.273.400,00 | 0,00 | -3.000.000,00 | 0,00 | -400.000,00 | 10.673.400,00 | 0,00 |
| pacifico-1102 | 30.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 30.000.000,00 | 0,00 |

**andino-1101 · partidas abiertas por antigüedad**

| Fecha | Clase | Referencia | Valor | Días | Tramo |
|---|---|---|---|---|---|
| 2026-07-20 | cheque pendiente de cobro | CH-0450 | -3.000.000,00 | 72 | 61-90 |
| 2026-09-30 | nota débito sin registrar | — | -400.000,00 | 0 | 0-30 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las respondió el motor con la propuesta por defecto o con lo que salía de los datos. La última fue "¿Se acepta la versión 1.6 de los términos?", respondida con "Sí, José Francisco Ñáñez, 2026-10-06".

## Fuentes

- `2026-09/20-bancos/andino-1101/auxiliar-libros.csv`
- `2026-09/20-bancos/andino-1101/extracto.xlsx`

El informe completo del motor está en `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-bank-reconcile.md`. Lo que mostré arriba es un resumen: en "Las preguntas que hizo" condensé las respuestas del motor.

Guardé la salida completa en `estado-finanzas/900123456-banco-andino/corridas/salida-bank-reconcile.md`. La corrida quedó registrada como `2026-10-06-bank-reconcile-1`.