---
name: attribution-record
description: "La atribución de las conversiones a las campañas con la regla que fija la organización: cada conversión cuenta una sola vez. Úsalo al revisar los resultados por campaña y por canal. Attribution, conversions, double counting."
---

# La atribución de las conversiones

`50-campanas/conversiones.*`: una fila por interacción que terminó en una conversión, con el código de la conversión, la fecha, la campaña y el canal. Una conversión puede tener varias filas. La regla con la que se atribuye —la última o la primera interacción— la fija la política de mercadeo en `attribution.rule`.

| Lo que encuentra | Señal |
|---|---|
| Una conversión que dos o más campañas cuentan como suya | `conversion_double_attributed` |
| Una conversión sin una campaña del plan a la cual atribuirse | `conversion_without_campaign` |

Varias interacciones de una misma campaña cuentan una sola vez y no son señal.

## Lo que no se hace

No se elige la regla ni se reparte una conversión entre campañas: la regla es de la organización.
