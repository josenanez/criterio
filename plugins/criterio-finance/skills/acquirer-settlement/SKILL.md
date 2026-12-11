---
name: acquirer-settlement
description: "Card and gateway sales against the acquirer's settlement: each batch with its settlement within the term, the net equal to the gross minus fee, withholding and chargeback, and the fee against the agreed rate. Use it when reviewing POS terminal, PSE or payment gateway settlements. Acquirer settlement, card processing fees, chargebacks. Liquidación de adquirentes, datáfonos, pasarelas."
---

# The acquirers' settlements

One folder per acquirer or gateway in `<YYYY-MM>/70-operaciones/adquirentes/<adquirente>/`:

| File | What it is | Columns |
|---|---|---|
| `ventas.*` | What the POS terminals or the gateway sold | batch, amount; date |
| `liquidacion.*` | What the acquirer settled | batch, gross, net; fee, withholding, chargeback, credit date |

Each acquirer's agreed rate is in `00-referencia/tarifas-adquirentes.*` (adquirente, comision_pct), with the same name as the folder. Without a rate, the fee is not compared and the report says so.

| What it finds | Signal |
|---|---|
| A batch sold without a settlement after `settlement_days` (5 by default) | `sale_unsettled` |
| A net other than the gross minus fee, withholding and chargeback | `settlement_short` |
| A fee above the agreed rate | `fee_over_rate` |
| An acquirer without sales or without a settlement for the period | `reconciliation_stale` |

If the export names the columns differently, they are recorded in `columns.acquirer_sales` and `columns.acquirer_settlement`.

## What is not done

Whether a chargeback is valid is not judged and nothing is claimed from the acquirer: the engine shows the difference with its citation and the person decides.
