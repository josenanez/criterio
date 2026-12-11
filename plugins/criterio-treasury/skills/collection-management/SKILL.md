---
name: collection-management
description: "Collection activity: each promise to pay against what was paid and each contact against the hours and frequency the organization's policy sets. Use it when reviewing collection activity, broken promises or contacts outside hours or too frequent. Collections management, promises to pay, contact limits. Gestión de cobranza, promesas de pago."
---

# Collection activity

`<YYYY-MM>/60-tesoreria/recaudo/gestiones.*`: one row per contact, with date, time, third party, channel, outcome and, if there was a promise, promesa_fecha and promesa_valor.

The contact limits are set by the organization in its treasury policy, under its country's law (in Colombia, Law 2300 of 2023):

| Concept | Value |
|---|---|
| `cobranza_hora_inicio`, `cobranza_hora_fin` | The allowed hours, in hours (7 and 19 are 7:00 and 19:00) |
| `cobranza_contactos_semana` | How many contacts the same debtor can receive in a week |

| What it finds | Signal |
|---|---|
| A promise past due and what was paid between the contact and the promised date does not cover it | `promise_broken` |
| A contact outside the policy's hours, or on a Sunday | `contact_outside_hours` |
| A debtor with more contacts in a week than the policy allows | `contact_too_frequent` |

Without hours or a limit in the policy, contacts are not compared and the report says so. The code does not interpret the law: it compares against what the organization wrote.

## What is not done

Nobody is contacted and no payment agreement is proposed: Áurea shows the contact with its citation and the person decides.
