---
name: capex-record
description: "The year's capital spending: each capital project with what was approved and what was spent, and the minutes that approve an additional amount. Use it when reviewing capital spending against the budget. Capex, approved vs executed investment. Inversión, proyectos de inversión."
---

# Capital spending

`presupuesto-<YYYY>/50-inversion/`: one row per capital project, with its code, its name, what was approved, what was spent to the cutoff and, if there are any, the minutes that approve an additional amount.

| What it finds | Signal |
|---|---|
| A project that spent more than approved, without minutes approving the difference | `capex_over_approved` |
| A project with spending and without an approved amount or minutes | `capex_without_approval` |

## What is not done

Whether a project continues, is extended or is cancelled is not decided: that belongs to the committee. The code compares what was spent with what was approved.
