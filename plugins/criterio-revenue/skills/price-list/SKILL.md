---
name: price-list
description: "Cada línea facturada contra la lista de precios vigente en la fecha de la factura, con el descuento de la línea. Úsalo al revisar la facturación contra la lista de precios. Price list, invoice pricing, price leakage."
---

# El precio facturado contra la lista

| Archivo | Qué es | Columnas |
|---|---|---|
| `00-referencia/lista-precios.*` | La lista de precios con la fecha desde la que rige cada precio | producto, precio; vigente_desde |
| `60-facturacion/lineas.*` | Las líneas facturadas en el periodo | factura, producto, precio_unitario; fecha, cliente, cantidad, descuento_pct |

El precio unitario tiene que ser el de la lista vigente en la fecha de la factura menos el descuento de la línea. Si el descuento está dentro de la política lo dice `discount-check`.

| Lo que encuentra | Señal |
|---|---|
| Una línea con un precio distinto del de la lista menos su descuento | `invoice_price_differs_from_list` |
| Una línea con un producto que no está en la lista vigente | `invoice_product_not_in_list` |

## Lo que no se hace

No se corrige una factura: se muestra la diferencia con su cita y la persona decide.
