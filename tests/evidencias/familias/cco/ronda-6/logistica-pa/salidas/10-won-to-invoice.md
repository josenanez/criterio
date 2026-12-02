# /criterio-revenue:won-to-invoice 

Los términos (versión 1.6) ya estaban aceptados, así que no registré ninguna aceptación nueva. Había dos configuraciones y usé la de `ingresos/155745678-2-2019`, que es la de este comando. Hay seis señales abiertas en 2026-11, con corte al 2026-11-05.

**Lo que hay que atender**

| # | Señal | Qué | Monto | Días |
|---|---|---|---|---|
| 1 | `signed_without_invoice` | CTR-2805, cliente 830028005, firmado el 2026-09-10, sin factura de Clara hasta el 2026-10-10 | 144,000.00 | 26 |
| 2 | `won_without_contract` | OPP-2808 Venta de equipos, ganada el 2026-10-05, sin contrato de Fidel con el cliente 830028002 | 90,000.00 | 31 |
| 3 | `won_without_contract` | OPP-2829 Venta directa 29, ganada el 2026-10-07, sin contrato con el cliente 830028008 | 72,000.00 | 29 |
| 4 | `signed_without_invoice` | CTR-2831, cliente 830028010, firmado el 2026-09-09, sin factura hasta el 2026-10-09 | 72,000.00 | 27 |
| 5 | `won_without_contract` | OPP-2828 Venta directa 28, ganada el 2026-10-06, sin contrato con el cliente 830028007 | 54,000.00 | 30 |
| 6 | `signed_without_invoice` | CTR-2830, cliente 830028009, firmado el 2026-09-08, sin factura hasta el 2026-10-08 | 54,000.00 | 28 |

**Lo que sí cruza**
- OPP-2801 tiene el contrato CTR-2801 y la factura FE-2801.
- OPP-2802 tiene el contrato CTR-2802 y la factura FE-2802.
- CTR-2803 sigue dentro del plazo de facturación, que vence el 2026-11-19.

**Lo que no se pudo procesar**
- No está la liquidación de 2026-11 en `50-comisiones/`.

El motor registró la corrida como `2026-11-05-won-to-invoice-1` con 9 hallazgos. El reporte completo, con las tablas y las fuentes, está en:
- `ingresos/2026-11/reporte-won-to-invoice.md`
- `corridas/salida-won-to-invoice.md` (copia de lo que te mostré)

No hubo preguntas en esta corrida.