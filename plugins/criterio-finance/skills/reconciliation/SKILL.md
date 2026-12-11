---
name: reconciliation
description: "How the engine reconciles: the statement against the book subledger in three passes, the classification of each open item, the aging, and the ledger against each account's subledger. Use it when reconciling banks or accounts, or explaining an open item or an unexplained difference. Bank reconciliation, account reconciliation, aging. Conciliación bancaria, partidas abiertas."
---

# The reconciliation

## Banks

One folder per account in `<YYYY-MM>/20-bancos/`, `<banco>-<últimos 4 dígitos>`, with the period's **statement** and **book subledger**. Each movement with a date, an amount (or debit and credit), a reference and, if it brings one, a balance.

The engine matches in three passes, and none is skipped:

1. **Exact reference and amount.**
2. **Amount and date** within the `bank_match_window_days` window (5 days by default); if there are several, the closest.
3. **Amount alone**, when it is unique on both sides.

What stays open is classified:

| Stays in | Amount | It is |
|---|---|---|
| Books, not in the bank | positive | deposit in transit |
| Books, not in the bank | negative | outstanding check |
| Bank, not in the books | positive | unrecorded credit note |
| Bank, not in the books | negative | unrecorded debit note |

The bank balance plus deposits in transit minus outstanding checks must equal the book balance plus unrecorded credit notes minus unrecorded debit notes. **The unexplained difference must be zero**; if it is not, a match did not close and it is flagged.

Each open item is `bank_unreconciled`; if it has also been open longer than `reconciling_item_days` (30 by default) at the cutoff date, `reconciling_item_aged`. The aging is shown in buckets of 0–30, 31–60, 61–90 and more than 90 days. An account without a statement or subledger for the period is `reconciliation_stale`.

## Accounts against subledgers

One file per account in `10-contabilidad/auxiliares/`, with the account number at the start of the name, and one row per open item with its amount. The trial balance against the sum of the subledger; a difference larger than the tolerance is `account_unreconciled`, and an account in `accounts.reconcile` without a subledger is `reconciliation_stale`.

## What is not done

The journal entry that would clear a difference is not proposed, and an item is not reclassified: it is shown and a person decides.
