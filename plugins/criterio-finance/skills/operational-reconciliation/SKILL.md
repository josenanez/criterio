---
name: operational-reconciliation
description: "Cómo cruza el motor cada interfaz del core con lo contabilizado, lote por lote: ACH, canje, cajeros, corresponsales, el switch de tarjetas o cualquier sistema que asiente por lotes. Úsalo al conciliar una interfaz, al explicar un lote sin contabilizar, contabilizado dos veces o por otro valor. Operational reconciliation, core-to-ledger interfaces, batch reconciliation."
---

# Las interfaces del core contra contabilidad

Una carpeta por interfaz en `<AAAA-MM>/70-operaciones/interfaces/<interfaz>/`, con dos archivos:

| Archivo | Qué es | Columnas |
|---|---|---|
| `core.*` | Lo que el sistema de origen dice que procesó, un lote por fila | lote, valor; fecha y descripción si las trae |
| `contabilizado.*` | Lo que contabilidad registró con ese número de lote | lote, valor; fecha, comprobante y descripción si las trae |

El cruce es por la identificación del lote (sin espacios, guiones ni mayúsculas). Ninguna cifra la suma el agente: la da el motor.

| Lo que encuentra | Señal |
|---|---|
| Un lote del core que no está en contabilidad | `interface_unposted` |
| Un lote contabilizado más de una vez, cada vez por el valor del core | `interface_double_posted` |
| Un lote contabilizado por un valor distinto del core, o contabilizado sin lote en el core | `interface_difference` |
| Una interfaz sin uno de sus dos archivos en el periodo | `reconciliation_stale` |

La tolerancia es la del país, o `amount_tolerance` de la configuración. Si la exportación nombra distinto las columnas, se registran en `columns.interface_core` y `columns.interface_books`.

## Lo que no se hace

No se decide por qué un lote no llegó ni se propone el asiento: el motor muestra el lote con su cita y la persona que conoce la interfaz lo explica.
