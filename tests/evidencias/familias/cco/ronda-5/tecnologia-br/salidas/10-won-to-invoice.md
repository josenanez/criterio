# /criterio-revenue:won-to-invoice 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.5.0), así que no hizo falta registrar una aceptación nueva. Nadie respondió preguntas y el motor no hizo ninguna.

Corrí el reporte de 2026-11 con corte al 2026-11-05 y la corrida quedó registrada con id `2026-11-05-won-to-invoice-1`.

# De lo ganado a la factura · Soluções Digitais do Tietê · periodo 2026-11

**Entidad:** Soluções Digitais do Tietê (45678901000175) · **Fecha de corte:** 2026-11-05 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.5.0 · **Comando:** `won-to-invoice`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2705: firmado con el cliente 61027005000100 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 400.000,00 | — | 26 | `contratos/CTR-2705.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2732 · Venda direta 32: ganada el 2026-10-07 por 200.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027008000136 | 200.000,00 | — | 29 | `10-crm/oportunidades-2026-11-03.csv` fila 21 |
| 3 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2731: firmado con el cliente 61027010000105 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 200.000,00 | — | 27 | `contratos/CTR-2731.json` |
| 4 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2731 · Venda direta 31: ganada el 2026-10-06 por 150.000,00 y las fichas de Fidel no tienen un contrato firmado con el cliente 61027007000191 | 150.000,00 | — | 30 | `10-crm/oportunidades-2026-11-03.csv` fila 20 |
| 5 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2730: firmado con el cliente 61027009000180 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 150.000,00 | — | 28 | `contratos/CTR-2730.json` |

## El resultado

| Oportunidad ganada | Cuenta | Monto | Ganada | Contrato (Fidel) | Factura (Clara) |
|---|---|---|---|---|---|
| OPP-2701 · Renovação de licenças | 001A0000270000AaQZ | 600.000,00 | 2026-10-10 | CTR-2701 | FE-2701 |
| OPP-2702 · Projeto de expansão | 001A0000270001AaQZ | 900.000,00 | 2026-10-22 | CTR-2702 | FE-2702 |
| OPP-2731 · Venda direta 31 | 001A0000270007AaQZ | 150.000,00 | 2026-10-06 | — | — |
| OPP-2732 · Venda direta 32 | 001A0000270008AaQZ | 200.000,00 | 2026-10-07 | — | — |

| Contrato | Cliente | Firmado | Plazo de facturación | Factura | Estado |
|---|---|---|---|---|---|
| CTR-2701 | 61027000000170 | 2026-10-13 | 2026-11-12 | FE-2701 | facturado |
| CTR-2702 | 61027001000114 | 2026-10-24 | 2026-11-23 | FE-2702 | facturado |
| CTR-2703 | 61027004000158 | 2026-10-20 | 2026-11-19 | — | en plazo |
| CTR-2705 | 61027005000100 | 2026-09-10 | 2026-10-10 | — | vencido |
| CTR-2730 | 61027009000180 | 2026-09-08 | 2026-10-08 | — | vencido |
| CTR-2731 | 61027010000105 | 2026-09-09 | 2026-10-09 | — | vencido |

Plazo de facturación configurado: 30 días. Los contratos y las facturas son los de las fichas de Fidel y de Clara: no se vuelven a procesar.

## Lo que no se pudo procesar

- `50-comisiones/`: no está la liquidación de 2026-11

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/oportunidades-2026-11-03.csv`
- `contratos/CTR-2705.json`
- `contratos/CTR-2730.json`
- `contratos/CTR-2731.json`

El reporte está en `estado-comercial/45678901000175-solucoes-digitais-do-tiete/ingresos/2026-11/reporte-won-to-invoice.md`. Copié ese mismo texto en `corridas/salida-won-to-invoice.md`, en la misma carpeta de estado.