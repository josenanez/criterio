---
name: external-identities
description: "Guest and external accounts, third parties' remote access, AI agents and who can both initiate and approve payments: each enabled guest against its sponsor, its expiry and its last sign-in, and each identity against the payment duties it holds. Use it when reviewing the directory export, the guest register or the payment authority matrix. External identities, guest accounts, Entra ID, segregation of duties. Invitados, cuentas externas, segregación de funciones."
---

# Identities from outside

Three tables in `20-accesos/`, each optional; what is missing is not compared and the report says so.

| File | What it is | Columns |
|---|---|---|
| `usuarios.*` | The directory's user export, as Microsoft Entra ID's *Download users* writes it (F-12) | userPrincipalName, userType; displayName, accountEnabled and, if the export brings it, the last interactive sign-in date |
| `invitados.*` | The organization's guest register | account, sponsor, expiry |
| `facultades-pago.*` | Who holds which payment duty in each system | identity, system, initiates, approves |
| `accesos-remotos.*` | Each third party's remote access to a system, including operational and connected equipment | third party, system; type, enabled, approved by, expiry |
| `agentes-ia.*` | The organization's AI agents in use | agent; owner, identity, permissions, activity log, status |

A guest is a row with `userType` Guest. A disabled account (`accountEnabled` false) is not compared. When the export brings the last sign-in as the whole `signInActivity` property, the engine takes the date out of it.

| What it finds | Signal |
|---|---|
| An enabled guest whose last interactive sign-in is older than `identity.guest_inactive_days` (90 by default), or who never signed in | `guest_account_inactive` |
| An enabled guest that is not in the guest register, has no sponsor there or whose expiry passed | `guest_account_unowned` |
| The same identity can initiate and approve payments in the same system | `payment_sod_conflict` |
| A third party's remote access still enabled with no approver, no expiry or past its expiry | `vendor_remote_access_uncontrolled` |
| An AI agent in use without an owner, without an identity of its own or without a log of its activity | `ai_agent_without_controls` |

A revoked access or a retired agent is not compared. An AI agent acts with permissions like any account: it needs someone who answers for it, an identity that is not a person's and a record of what it did.

## What is not done

No account is disabled, no guest is removed and no duty is reassigned: the engine shows each case with its citation and the account's owner decides.
