---
name: policy-exceptions
description: "Exceptions to security controls: each with its control, its owner, who approved it, its expiry and its compensating control. Use it when reviewing the active exceptions. Security policy exceptions, expiry, approval. Excepciones a los controles, vencimiento, aprobación."
---

# Control exceptions

`10-controles/excepciones.*`: one row per exception, with its code, the Annex A control it exempts, the owner, who approved it, the date it expires, its status (active or closed) and the compensating control, if there is one.

| What it finds | Signal |
|---|---|
| An exception still active after its expiry | `exception_expired` |
| An active exception without who approved it | `exception_without_approval` |
| An active exception without an owner | `exception_without_owner` |

A closed exception is not a signal, even if it expired.

## What is not done

It is not decided whether an exception is renewed or whether the compensating control is enough: that belongs to the risk owner.
