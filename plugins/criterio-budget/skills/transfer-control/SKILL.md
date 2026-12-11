---
name: transfer-control
description: "Budget transfers, additions and reductions: how they are detected by comparing versions, how they are matched with the minutes that approve them and what minutes without an applied change are. Use it when reviewing the year's transfers or a new budget version. Budget transfers, approvals, minutes. Traslados presupuestales, actas."
---

# Transfers and their minutes

The engine compares each version in `10-aprobado/` with the previous one, line by line. Each line that changed is a movement:

- **Transfer**, if the budget total did not change: what goes up in one line goes down in another.
- **Addition** or **reduction**, if the total changed.

Each movement is matched with those of the minutes in the record (`minutes`, types `traslado`, `adicion` and `reduccion`): the source line with what went down, the destination line with what went up, and the amount. A change without minutes is `transfer_without_approval`. A movement in minutes that does not appear in any version is listed as *minutes without an applied change*: what was approved did not reach the budget.

Tomás does not approve or record transfers: he shows which ones have their minutes and which do not.
