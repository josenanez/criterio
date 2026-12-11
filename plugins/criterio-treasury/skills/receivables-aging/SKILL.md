---
name: receivables-aging
description: "Receivables by age against the credit policy: each customer against their credit limit and each overdue invoice against the days past due that require collection action. Use it when reviewing receivables at the cutoff, a customer over their limit or an overdue invoice without action. Accounts receivable aging, credit limits, overdue. Cartera por edades, cupos."
---

# Receivables against the credit policy

`<YYYY-MM>/60-tesoreria/recaudo/cartera.*`: one row per document with a balance at the cutoff, with document, third party, amount and due date.

The treasury policy (`00-referencia/politica-tesoreria.*`, one row per rule: concept, reference, value) brings:

| Concept | Reference | Value |
|---|---|---|
| `cupo` | the customer's ID | the approved credit limit |
| `dias_mora_gestion` | — | the days past due after which an invoice must have collection action |

| What it finds | Signal |
|---|---|
| A customer whose balance exceeds their limit | `customer_over_limit` |
| An invoice more days past due than `dias_mora_gestion` and without recorded action since its due date | `overdue_without_action` |

The report shows the receivables in buckets: current, 1–30, 31–60, 61–90 and more than 90 days past due.

## What is not done

The allowance is not calculated and the customer is not rated: the organization's model defines that and a person decides.
