---
name: collection-record
description: "How each payment received is matched with the invoice or obligation it was applied to: unapplied payments, payments applied for more than they are worth and payments applied to another third party's account. Use it when reviewing the period's collections, an unidentified deposit or an application that does not tie. Cash application, unidentified payments, collections. Recaudo, pagos sin aplicar."
---

# Collections applied

In `<YYYY-MM>/60-tesoreria/recaudo/`:

| File | What it is | Columns |
|---|---|---|
| `recaudos.*` | Each payment received: bank, PSE, banking agent or collection agreement | reference, amount; date, third party, channel |
| `aplicacion.*` | Which invoice or obligation each payment was applied to | reference, amount; document, third party |

The matching is by the payment reference. The engine gives the figures.

| What it finds | Signal |
|---|---|
| A payment without any application | `payment_unidentified` |
| A payment applied for more than it is worth | `payment_double_applied` |
| A payment from one third party applied to another's account | `payment_misapplied` |

If the export names the columns differently, they are recorded in `columns.collections` and `columns.collections_applied`.

## What is not done

A payment is not applied or moved from one account to another: Áurea shows it with its citation and the person decides.
