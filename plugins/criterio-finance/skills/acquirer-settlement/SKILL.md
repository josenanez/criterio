---
name: acquirer-settlement
description: "Las ventas con tarjeta y por pasarela contra la liquidación del adquirente: cada lote con su liquidación dentro del plazo, el neto igual al bruto menos comisión, retención y contracargo, y la comisión contra la tarifa pactada. Úsalo al revisar liquidaciones de datáfonos, PSE o pasarelas de pago. Acquirer settlement, card processing fees, chargebacks."
---

# Las liquidaciones de los adquirentes

Una carpeta por adquirente o pasarela en `<AAAA-MM>/70-operaciones/adquirentes/<adquirente>/`:

| Archivo | Qué es | Columnas |
|---|---|---|
| `ventas.*` | Lo que vendieron los datáfonos o la pasarela | lote, valor; fecha |
| `liquidacion.*` | Lo que el adquirente liquidó | lote, bruto, neto; comision, retencion, contracargo, fecha_abono |

La tarifa pactada de cada adquirente está en `00-referencia/tarifas-adquirentes.*` (adquirente, comision_pct), con el mismo nombre de la carpeta. Sin tarifa, la comisión no se compara y el reporte lo dice.

| Lo que encuentra | Señal |
|---|---|
| Un lote vendido sin liquidación después de `settlement_days` (5 por defecto) | `sale_unsettled` |
| Un neto distinto del bruto menos comisión, retención y contracargo | `settlement_short` |
| Una comisión que pasa la tarifa pactada | `fee_over_rate` |
| Un adquirente sin ventas o sin liquidación del periodo | `reconciliation_stale` |

Si la exportación nombra distinto las columnas, se registran en `columns.acquirer_sales` y `columns.acquirer_settlement`.

## Lo que no se hace

No se juzga si un contracargo procede ni se reclama al adquirente: el motor muestra la diferencia con su cita y la persona decide.
