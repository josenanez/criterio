---
name: suspense-accounts
description: "Suspense, transitory and unapplied accounts: each item with its age and the account with its owner. Use it when reviewing unapplied items, unidentified deposits or transfers that were not closed, or when configuring which accounts are suspense accounts. Suspense accounts, clearing accounts, unapplied items, aging. Cuentas puente, partidas por aplicar."
---

# Suspense and unapplied accounts

The accounts are those in `accounts.suspense` in the configuration, by prefix (like `2905` or `1690`), and their items, each one's subledger in `<YYYY-MM>/10-contabilidad/auxiliares/`, with the account number at the start of the name: date, document, description and amount.

Each account's owner comes from `00-referencia/responsables-cuentas.*` (cuenta, responsable); the longest matching prefix is the one that counts.

| What it finds | Signal |
|---|---|
| An item older than `suspense_item_days` (30 by default) at the cutoff date | `suspense_item_aged` |
| An account with items and without an owner in the reference | `suspense_without_owner` |
| An account in the configuration without a subledger for the period | `reconciliation_stale` |

The report shows each account with its balance and its items in buckets of 0–30, 31–60, 61–90 and more than 90 days.

## What is not done

An item is not applied to a customer or reclassified: the suspense account is shown with its owner and that person decides.
