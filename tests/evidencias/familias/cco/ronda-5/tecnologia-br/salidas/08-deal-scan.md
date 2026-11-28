# /criterio-revenue:deal-scan 

No llegaron documentos nuevos ni cambiados desde la última corrida. Las cinco cotizaciones de `40-cotizaciones/` ya estaban en la ficha y coinciden con sus documentos, así que no agregué nada. El reporte vuelve a mostrar las señales que siguen abiertas.

# Qué cambió en lo vendido · Soluções Digitais do Tietê · periodo 2026-10

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.5.0 · **Comando:** `deal-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2705: firmado con el cliente 61027005000100 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 400.000,00 | — | 26 | `contratos/CTR-2705.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2732 · Venda direta 32: ganada el 2026-10-07 por 200.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027008000136 | 200.000,00 | — | 29 | `10-crm/oportunidades-2026-11-03.csv` fila 21 |
| 3 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2731: firmado con el cliente 61027010000105 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 200.000,00 | — | 27 | `contratos/CTR-2731.json` |
| 4 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2731 · Venda direta 31: ganada el 2026-10-06 por 150.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027007000191 | 150.000,00 | — | 30 | `10-crm/oportunidades-2026-11-03.csv` fila 20 |
| 5 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2730: firmado con el cliente 61027009000180 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 150.000,00 | — | 28 | `contratos/CTR-2730.json` |
| 6 | La comisión liquidada no es la que da el plan sobre lo cerrado y facturado (`commission_differs_from_plan`) | 2026-10 · 005A0000rafael: se liquidaron 30.000,00 y el plan da 27.000,00 sobre lo ganado y facturado (OPP-2702) | 3.000,00 | — | — | `50-comisiones/apuracao-de-comissoes-2026-10.csv` fila 3 |
| 7 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2703 · OPP-2703: el 22 % cae en el nivel 3, que pide la aprobación de diretor geral, y lo aprobó Marta Gil como gerente comercial | 319.000,00 | — | — | `40-cotizaciones/COT-2703_cotacao.pdf, p. 1` · `00-referencia/matriz-de-descontos.csv` fila 4 |
| 8 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2705 · OPP-2730: el 22 % cae en el nivel 3, que pide la aprobación de diretor geral, y lo aprobó Marta Gil como gerente comercial | 132.000,00 | — | — | `40-cotizaciones/COT-2705_cotacao.pdf, p. 1` · `00-referencia/matriz-de-descontos.csv` fila 4 |
| 9 | Un descuento supera el tope de su nivel y no tiene la aprobación que pide la matriz, o ningún nivel lo cubre (`discount_outside_policy`) | COT-2704 · OPP-2729: el 22 % cae en el nivel 3, que pide la aprobación de diretor geral, y lo aprobó Marta Gil como gerente comercial | 121.000,00 | — | — | `40-cotizaciones/COT-2704_cotacao.pdf, p. 1` · `00-referencia/matriz-de-descontos.csv` fila 4 |

## El resultado

**Cotizaciones en la ficha:** 5 · **Exportación:** `10-crm/oportunidades-2026-11-03.csv`

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- COT-2701 no trae aprobación escrita («Desconto dentro do nível sem aprovação»): ¿se registra sin aprobador? → Sí: se deja sin aprobador, como lo dice el documento; la matriz dice si el nivel la pedía.
- COT-2704 se asocia en el documento a OPP-2729, no a OPP-2704: ¿a cuál oportunidad va? → A OPP-2729, como lo dice el documento.

## Fuentes

- `00-referencia/matriz-de-descontos.csv`
- `10-crm/oportunidades-2026-11-03.csv`
- `40-cotizaciones/COT-2703_cotacao.pdf, p. 1`
- `40-cotizaciones/COT-2704_cotacao.pdf, p. 1`
- `40-cotizaciones/COT-2705_cotacao.pdf, p. 1`
- `50-comisiones/apuracao-de-comissoes-2026-10.csv`
- `contratos/CTR-2705.json`
- `contratos/CTR-2730.json`
- `contratos/CTR-2731.json`

---

La corrida quedó registrada como `2026-11-05-deal-scan-1`, y lo que se mostró está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/corridas/salida-deal-scan.md`. La aceptación de términos ya estaba vigente (José Francisco Ñáñez, 2026-11-05), así que no hubo que registrarla de nuevo.