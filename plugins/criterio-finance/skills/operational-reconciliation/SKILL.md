---
name: operational-reconciliation
description: "How the engine matches each core interface with what was booked, batch by batch: ACH, check clearing, ATMs, banking agents, the card switch or any system that posts in batches. Use it when reconciling an interface, or explaining a batch that was not booked, booked twice or for another amount. Operational reconciliation, core-to-ledger interfaces, batch reconciliation. Conciliación operativa, interfaces del core."
---

# The core interfaces against the books

One folder per interface in `<YYYY-MM>/70-operaciones/interfaces/<interfaz>/`, with two files:

| File | What it is | Columns |
|---|---|---|
| `core.*` | What the source system says it processed, one batch per row | batch, amount; date and description if it brings them |
| `contabilizado.*` | What accounting recorded with that batch number | batch, amount; date, voucher and description if it brings them |

The matching is by the batch identifier (without spaces, hyphens or capitals). The agent adds up no figure: the engine gives it.

| What it finds | Signal |
|---|---|
| A core batch that is not in the books | `interface_unposted` |
| A batch booked more than once, each time for the core's amount | `interface_double_posted` |
| A batch booked for an amount other than the core's, or booked with no batch in the core | `interface_difference` |
| An interface missing one of its two files in the period | `reconciliation_stale` |

The tolerance is the country's, or `amount_tolerance` in the configuration. If the export names the columns differently, they are recorded in `columns.interface_core` and `columns.interface_books`.

## What is not done

Why a batch did not arrive is not decided and no journal entry is proposed: the engine shows the batch with its citation and the person who knows the interface explains it.
