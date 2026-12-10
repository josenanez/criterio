---
name: expense-record
description: "The office's travel expenses against the caps of the travel policy and against their support. Use it when settling a trip's expenses. Travel expenses, policy limits, receipts. Gastos de viaje, legalización, topes de la política, soportes."
---

# The travel expenses

`30-viajes/gastos.*`: one row per expense, with its code, the trip, the date, the category (lodging, meals, transport), the amount and the support. The caps per category are set by the organization's travel policy in `expenses.limits`; a category without a cap is not compared.

| What it finds | Signal |
|---|---|
| An expense above its category's cap in the policy | `expense_over_policy` |
| An expense without support | `expense_without_receipt` |

## What is not done

An expense is not approved or rejected: that belongs to whoever settles it.
