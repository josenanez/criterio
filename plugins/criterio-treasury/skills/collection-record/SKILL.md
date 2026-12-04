---
name: collection-record
description: "Cómo se cruza cada pago recibido con la factura u obligación a la que se aplicó: los pagos sin aplicar, los aplicados por más de lo que valen y los aplicados a la cuenta de otro tercero. Úsalo al revisar el recaudo del periodo, una consignación sin identificar o una aplicación que no cuadra. Cash application, unidentified payments, collections."
---

# El recaudo aplicado

En `<AAAA-MM>/60-tesoreria/recaudo/`:

| Archivo | Qué es | Columnas |
|---|---|---|
| `recaudos.*` | Cada pago recibido: banco, PSE, corresponsal o convenio de recaudo | referencia, valor; fecha, tercero, canal |
| `aplicacion.*` | A qué factura u obligación se aplicó cada pago | referencia, valor; documento, tercero |

El cruce es por la referencia del pago. Las cifras las da el motor.

| Lo que encuentra | Señal |
|---|---|
| Un pago sin ninguna aplicación | `payment_unidentified` |
| Un pago aplicado por más de lo que vale | `payment_double_applied` |
| Un pago de un tercero aplicado a la cuenta de otro | `payment_misapplied` |

Si la exportación nombra distinto las columnas, se registran en `columns.collections` y `columns.collections_applied`.

## Lo que no se hace

No se aplica un pago ni se mueve de una cuenta a otra: Áurea lo muestra con su cita y la persona decide.
