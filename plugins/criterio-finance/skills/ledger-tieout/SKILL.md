---
name: ledger-tieout
description: "The tie-out of the trial balance and the general ledger: debits against credits, opening balance plus movements against closing balance, the ledger against the trial balance account by account and the balances contrary to their nature. Use it when reviewing the period's tie-out or explaining an account's difference. Trial balance, general ledger tie-out. Cuadre del balance, libro mayor."
---

# The tie-out

The period's trial balance (`10-contabilidad/balance-comprobacion`) and general ledger (`10-contabilidad/libro-mayor`), against themselves and against each other:

- **Debits against credits** in the trial balance. If they do not add up to the same, `trial_balance_unbalanced`.
- **Opening balance plus debits minus credits against closing balance**, account by account.
- **The ledger against the trial balance**, account by account: the ledger movements of each leaf account in the trial balance —including its subaccounts— against its debits and credits. An account with ledger movements that is not in the trial balance is also a difference. All of that is `ledger_vs_trial_balance`.
- **Balances contrary to their nature**: a bank or an inventory closing in credit, a supplier closing in debit. The nature is the one the trial balance itself brings (Siigo and Alegra export it) or the one in the organization's chart of accounts (`00-referencia/plan-de-cuentas`, column `naturaleza`). It is `balance_contrary_to_nature` only when the nature is the account's —or that of a group of four digits or more—: the class's (1, debit) does not see contra accounts, like accumulated depreciation, and those are only listed. An overdraft or a negative inventory may have an explanation; the signal asks someone to give it (CFO-17).

The tolerance is the configuration's; if it does not set one, the country's: in Colombia, the ±2.00 margin the DIAN technical annex allows in monetary values (F-01, 5.2.1.1).

Clara does not post or correct journal entries.
