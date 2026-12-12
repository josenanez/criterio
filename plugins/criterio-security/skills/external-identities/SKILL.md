---
name: external-identities
description: "Guest and external accounts and who can both initiate and approve payments: each enabled guest against its sponsor, its expiry and its last sign-in, and each identity against the payment duties it holds. Use it when reviewing the directory export, the guest register or the payment authority matrix. External identities, guest accounts, Entra ID, segregation of duties. Invitados, cuentas externas, segregación de funciones."
---

# Identities from outside

Three tables in `20-accesos/`, each optional; what is missing is not compared and the report says so.

| File | What it is | Columns |
|---|---|---|
| `usuarios.*` | The directory's user export, as Microsoft Entra ID's *Download users* writes it (F-12) | userPrincipalName, userType; displayName, accountEnabled and, if the export brings it, the last interactive sign-in date |
| `invitados.*` | The organization's guest register | account, sponsor, expiry |
| `facultades-pago.*` | Who holds which payment duty in each system | identity, system, initiates, approves |

A guest is a row with `userType` Guest. A disabled account (`accountEnabled` false) is not compared. When the export brings the last sign-in as the whole `signInActivity` property, the engine takes the date out of it.

| What it finds | Signal |
|---|---|
| An enabled guest whose last interactive sign-in is older than `identity.guest_inactive_days` (90 by default), or who never signed in | `guest_account_inactive` |
| An enabled guest that is not in the guest register, has no sponsor there or whose expiry passed | `guest_account_unowned` |
| The same identity can initiate and approve payments in the same system | `payment_sod_conflict` |

## What is not done

No account is disabled, no guest is removed and no duty is reassigned: the engine shows each case with its citation and the account's owner decides.
