# /criterio-revenue:deal-scan 

No hay cotizaciones nuevas en esta corrida. Desde la corrida anterior no entró, cambió ni se borró ningún documento. Las 5 cotizaciones de `40-cotizaciones/` ya estaban en la ficha de 2026-10 desde el setup, así que no las volví a extraer. Los términos están vigentes y no hubo preguntas.

# Qué cambió en lo vendido · Telecomunicaciones Empresariales del Pichincha Sintéticas · periodo 2026-10

**Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas (1790345688001) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.6.0 · **Comando:** `deal-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2905: firmado con el cliente 1792900069001 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 128,000.00 | — | 26 | `contratos/CTR-2905.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2908 · Venta de equipos: ganada el 2026-10-05 por 80,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900034001 | 80,000.00 | — | 31 | `10-crm/oportunidades-2026-11-03.xlsx` fila 9 |
| 3 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2929 · Venta directa 29: ganada el 2026-10-07 por 64,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900093001 | 64,000.00 | — | 29 | `10-crm/oportunidades-2026-11-03.xlsx` fila 19 |
| 4 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2931: firmado con el cliente 1792900115001 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 64,000.00 | — | 27 | `contratos/CTR-2931.json` |
| 5 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2928 · Venta directa 28: ganada el 2026-10-06 por 48,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900085001 | 48,000.00 | — | 30 | `10-crm/oportunidades-2026-11-03.xlsx` fila 18 |
| 6 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2930: firmado con el cliente 1792900107001 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 48,000.00 | — | 28 | `contratos/CTR-2930.json` |
| 7 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2903 · OPP-2903: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 102,080.00 | — | — | `40-cotizaciones/COT-2903_cotizacion.pdf, p. 1` · `00-referencia/matriz-descuentos.csv` fila 4 |
| 8 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2905 · OPP-2927: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 45,760.00 | — | — | `40-cotizaciones/COT-2905_cotizacion.pdf, p. 1` · `00-referencia/matriz-descuentos.csv` fila 4 |
| 9 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2904 · OPP-2926: el 22 % cae en el nivel 3, que pide la aprobación de gerente general, y lo aprobó Marta Gil como gerente comercial | 42,240.00 | — | — | `40-cotizaciones/COT-2904_cotizacion.pdf, p. 1` · `00-referencia/matriz-descuentos.csv` fila 4 |

## El resultado

**Cotizaciones en la ficha:** 5 · **Exportación:** `10-crm/oportunidades-2026-11-03.xlsx`

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-descuentos.csv`
- `10-crm/oportunidades-2026-11-03.xlsx`
- `40-cotizaciones/COT-2903_cotizacion.pdf, p. 1`
- `40-cotizaciones/COT-2904_cotizacion.pdf, p. 1`
- `40-cotizaciones/COT-2905_cotizacion.pdf, p. 1`
- `contratos/CTR-2905.json`
- `contratos/CTR-2930.json`
- `contratos/CTR-2931.json`

---

Quedó registrada como corrida `2026-11-05-deal-scan-1`, con 9 hallazgos.