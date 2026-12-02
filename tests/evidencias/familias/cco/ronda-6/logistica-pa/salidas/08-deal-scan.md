# /criterio-revenue:deal-scan 

No hubo archivos nuevos ni modificados desde la corrida anterior. Las cinco cotizaciones de `40-cotizaciones/` ya estaban en la ficha del periodo, así que no hubo nada que extraer. Las señales salen de volver a calcular sobre esa misma ficha.

# Qué cambió en lo vendido · Operadora Logística de Colón Sintética · periodo 2026-10

**Entidad:** Operadora Logística de Colón Sintética (155745678-2-2019) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.6.0 · **Comando:** `deal-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2805: firmado con el cliente 830028005 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 144,000.00 | — | 26 | `contratos/CTR-2805.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2808 · Venta de equipos: ganada el 2026-10-05 por 90,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028002 | 90,000.00 | — | 31 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 9 |
| 3 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2829 · Venta directa 29: ganada el 2026-10-07 por 72,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028008 | 72,000.00 | — | 29 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 19 |
| 4 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2831: firmado con el cliente 830028010 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 72,000.00 | — | 27 | `contratos/CTR-2831.json` |
| 5 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2828 · Venta directa 28: ganada el 2026-10-06 por 54,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 830028007 | 54,000.00 | — | 30 | `10-crm/hubspot-crm-exports-deals-2026-11-03.csv` fila 18 |
| 6 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2830: firmado con el cliente 830028009 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 54,000.00 | — | 28 | `contratos/CTR-2830.json` |
| 7 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2803 · OPP-2803: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 114,840.00 | — | — | `40-cotizaciones/COT-2803_cotizacion.pdf` · `00-referencia/matriz-descuentos.csv` fila 4 |
| 8 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2805 · OPP-2827: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 51,480.00 | — | — | `40-cotizaciones/COT-2805_cotizacion.pdf` · `00-referencia/matriz-descuentos.csv` fila 4 |
| 9 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2804 · OPP-2826: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 47,520.00 | — | — | `40-cotizaciones/COT-2804_cotizacion.pdf` · `00-referencia/matriz-descuentos.csv` fila 4 |

## El resultado

**Cotizaciones en la ficha:** 5 · **Exportación:** `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-descuentos.csv`
- `10-crm/hubspot-crm-exports-deals-2026-11-03.csv`
- `40-cotizaciones/COT-2803_cotizacion.pdf`
- `40-cotizaciones/COT-2804_cotizacion.pdf`
- `40-cotizaciones/COT-2805_cotizacion.pdf`
- `contratos/CTR-2805.json`
- `contratos/CTR-2830.json`
- `contratos/CTR-2831.json`

---

La corrida quedó registrada como `2026-11-05-deal-scan-1`, con 9 hallazgos. Lo que se muestra arriba quedó guardado en `<espacio>/estado-comercial/155745678-2-2019-operadora-logistica-de-colon-sintetica/corridas/salida-deal-scan.md`.