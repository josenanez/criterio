---
name: variance-analysis
description: "How actuals against the budget are calculated: the approved version, approved to the cutoff, actuals from the books with the account mapping, committed, available and variance. Use it when preparing the actuals report or explaining a variance. Budget vs actual, variance, commitments. Ejecución presupuestal, desviación."
---

# Actuals against the budget

## The pieces

- **The current version**: the most recent one in `presupuesto-<YYYY>/10-aprobado/`, unless the configuration sets another in `budget.approved_version`. Each version carries `v<N>` and its date in the name, and per row `area`, `linea` and the twelve months (`ene` to `dic`) or a `total`. `transfer-log` checks that each change against the previous version has its minutes.
- **Actuals** come from each period's `10-contabilidad/` of the year up to the cutoff: the movements of the expense accounts (`budget.expense_prefixes`, 5, 6 and 7 by default), debit minus credit, mapped to their line with `00-referencia/mapeo-presupuesto` (account, cost center, area, line). Tomás does not recalculate the books: he uses the ones Clara closed.
- **Committed**: the balance still to be spent in the most recent file in `20-compromisos/`.

## The figures, by area and line

| Figure | How |
|---|---|
| Approved to the cutoff | The sum of the months up to the cutoff; without a monthly distribution, the year's proportion, and the report says so |
| Available | Approved for the year minus actuals minus committed |
| Variance | Actuals minus approved to the cutoff, and its percentage |

## The signals

- `variance_over_threshold`: the variance exceeds `variance_pct` (10 % by default), above or below.
- `committed_near_approved`: actuals plus committed reach `committed_pct` (95 %) of what was approved for the year.
- `spend_without_budget_line`: spending the mapping takes to no line, or a commitment on a line the budget does not have.
- `declared_vs_evidence`: the area declares itself within budget and one of its lines exceeds the threshold or its forecast exceeds what was approved.
- `project_budget_mismatch`: if the organization uses the PMO family, the budget approved in a project's record (`money.approved`) is not that of the line with its code.
