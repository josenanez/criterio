# /criterio-revenue:won-to-invoice 

Términos vigentes (versión 1.6, aceptados). El reporte de 2026-11 trae seis señales: tres oportunidades ganadas sin contrato y tres contratos firmados sin factura dentro del plazo.

# De lo ganado a la factura · Telecomunicaciones Empresariales del Pichincha Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas (1790345688001) · **Fecha de corte:** 2026-11-05 · **Procesado:** 2026-11-05 · **Agente:** Valeria, versión 1.6.0 · **Comando:** `won-to-invoice`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2905: firmado con el cliente 1792900069001 el 2026-09-10 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-10 | 128,000.00 | — | 26 | `contratos/CTR-2905.json` |
| 2 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2908 · Venta de equipos: ganada el 2026-10-05 por 80,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900034001 | 80,000.00 | — | 31 | `10-crm/oportunidades-2026-11-03.xlsx` fila 9 |
| 3 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2929 · Venta directa 29: ganada el 2026-10-07 por 64,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900093001 | 64,000.00 | — | 29 | `10-crm/oportunidades-2026-11-03.xlsx` fila 19 |
| 4 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2931: firmado con el cliente 1792900115001 el 2026-09-09 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-09 | 64,000.00 | — | 27 | `contratos/CTR-2931.json` |
| 5 | Una oportunidad ganada no tiene su contrato firmado en la ficha de Fidel (`won_without_contract`) | OPP-2928 · Venta directa 28: ganada el 2026-10-06 por 48,000.00 y las fichas de Fidel no tienen un contrato firmado con el cliente 1792900085001 | 48,000.00 | — | 30 | `10-crm/oportunidades-2026-11-03.xlsx` fila 18 |
| 6 | Un contrato firmado no tiene su factura en la ficha de Clara dentro del plazo de facturación (`signed_without_invoice`) | CTR-2930: firmado con el cliente 1792900107001 el 2026-09-08 y las fichas de Clara no tienen una factura emitida a ese cliente hasta el 2026-10-08 | 48,000.00 | — | 28 | `contratos/CTR-2930.json` |

## El resultado

| Oportunidad ganada | Cuenta | Monto | Ganada | Contrato (Fidel) | Factura (Clara) |
|---|---|---|---|---|---|
| OPP-2901 · Renovación de licencias | Banco del Austro Sintético S.A. | 192,000.00 | 2026-10-10 | CTR-2901 | FE-2901 |
| OPP-2902 · Proyecto de expansión | Cadena de Farmacias de Quito Sintética S.A. | 288,000.00 | 2026-10-22 | CTR-2902 | FE-2902 |
| OPP-2908 · Venta de equipos | Exportadora Bananera del Oro Sintética S.A. | 80,000.00 | 2026-10-05 | — | — |
| OPP-2928 · Venta directa 28 | Cliente Comercial 2950 S.A. | 48,000.00 | 2026-10-06 | — | — |
| OPP-2929 · Venta directa 29 | Cliente Comercial 2951 S.A. | 64,000.00 | 2026-10-07 | — | — |

| Contrato | Cliente | Firmado | Plazo de facturación | Factura | Estado |
|---|---|---|---|---|---|
| CTR-2901 | 1792900018001 | 2026-10-13 | 2026-11-12 | FE-2901 | facturado |
| CTR-2902 | 1792900026001 | 2026-10-24 | 2026-11-23 | FE-2902 | facturado |
| CTR-2903 | 1792900050001 | 2026-10-20 | 2026-11-19 | — | en plazo |
| CTR-2905 | 1792900069001 | 2026-09-10 | 2026-10-10 | — | vencido |
| CTR-2930 | 1792900107001 | 2026-09-08 | 2026-10-08 | — | vencido |
| CTR-2931 | 1792900115001 | 2026-09-09 | 2026-10-09 | — | vencido |

Plazo de facturación configurado: 30 días. Los contratos y las facturas son los de las fichas de Fidel y de Clara: no se vuelven a procesar.

## Lo que no se pudo procesar

- `50-comisiones/`: no está la liquidación de 2026-11

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-crm/oportunidades-2026-11-03.xlsx`
- `contratos/CTR-2905.json`
- `contratos/CTR-2930.json`
- `contratos/CTR-2931.json`

La corrida quedó registrada como `2026-11-05-won-to-invoice-1`. La salida completa está en `corridas/salida-won-to-invoice.md`, dentro de la carpeta de estado de la entidad.