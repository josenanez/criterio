---
name: pricing-disclosure
description: "Las tasas, costos y tarifas que se publican contra el tarifario vigente el día de la publicación. Úsalo al revisar los precios de una pieza, un tarifario o la información al consumidor financiero. Pricing disclosure, published rates, consumer information."
---

# Los precios publicados

| Archivo | Qué es | Columnas |
|---|---|---|
| `00-politica/tarifario.*` | Las tasas, costos y tarifas vigentes, con la fecha desde la que rigen | producto, concepto, valor; vigente_desde |
| `10-piezas/precios-publicados.*` | Lo que cada pieza publica | pieza, producto, concepto, valor_publicado; publicado, canal |

Lo publicado tiene que ser exactamente lo vigente en el tarifario el día en que se publicó.

| Lo que encuentra | Señal |
|---|---|
| Un valor publicado distinto del vigente en el tarifario | `published_price_differs` |
| Un concepto publicado que el tarifario no trae vigente | `published_price_without_rate` |

## Lo que no se hace

No se calcula una tasa ni se juzga si un cobro es permitido: se compara lo publicado con lo que la organización tiene vigente.
