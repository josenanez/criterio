# /criterio-revenue:price-list-check 

Dos líneas facturadas de 2026-11 no cuadran con la lista de precios vigente.

# El precio contra la lista · Manufacturas del Bajío · periodo 2026-11

**Entidad:** Manufacturas del Bajío (MBA120315KT4) · **Fecha de corte:** 2026-11-05 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.7.0 · **Comando:** `price-list-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una línea facturada tiene un precio distinto del de la lista vigente menos su descuento (`invoice_price_differs_from_list`) | factura FV-902: Soporte mensual a 120.00 y la lista dice 150.00 | -360.00 | — | — | `60-facturacion/lineas.csv` fila 3 · `00-referencia/lista-precios.csv` fila 3 |
| 2 | Una línea facturada tiene un producto que no está en la lista vigente (`invoice_product_not_in_list`) | factura FV-904: Capacitación a la medida no está en la lista de precios vigente el 2026-10-24 | — | — | — | `60-facturacion/lineas.csv` fila 5 |

## El resultado

**Líneas facturadas:** 4 · **con un precio distinto de la lista:** 1 · **con un producto fuera de la lista:** 1

El descuento se compara contra la política en discount-check; aquí se compara el precio contra la lista y el descuento de la línea.

## Lo que no se pudo procesar

- `50-comisiones/`: no está la liquidación de 2026-11

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/lista-precios.csv`
- `60-facturacion/lineas.csv`

---
Los términos ya estaban vigentes y aceptados en la versión 1.7.0, así que no registré ninguna aceptación nueva. Guardé la salida en `estado-comercial/MBA120315KT4-manufacturas-del-bajio/corridas/salida-price-list-check.md` y registré la corrida con el id `2026-11-05-price-list-check-1`.