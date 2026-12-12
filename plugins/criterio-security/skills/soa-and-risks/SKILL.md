---
name: soa-and-risks
description: "The statement of applicability and the risk register: what an applicable and implemented control is, its owner and its periodicity, and what a risk acceptance with its review date is. Use it when reviewing the statement in `00-referencia/` or the register in `40-riesgos/`. Statement of applicability, risk register, risk acceptance. Declaración de aplicabilidad, registro de riesgos, aceptación de riesgo."
---

# The statement of applicability and the risk register

## The statement of applicability

It is the table in which the organization says which controls it applies and why. Its vocabulary is usually that of Annex A of ISO/IEC 27001:2022 (F-03), but **the engine does not carry the standard**: it takes each control with the number and name the organization gives it. `A.8.13`, `8.13` and `A 8.13 Information backup` are the same control.

- **Applicable**: yes or no. A control that does not apply is not reviewed.
- **Status**: the one the organization states. The engine asks for evidence only from those shown as **implemented or operating**; one being implemented does not ask for it yet.
- **Owner**: who answers for the control. An applicable control without an owner is a signal.
- **Periodicity**: how often there has to be evidence that it operated —monthly, quarterly, half-yearly, yearly or a number of days—. Without a periodicity, the engine asks for some evidence, not a recent one.

**No one declares a control compliant here.** The engine says which one has no evidence and which one's evidence is stale; the conclusion belongs to a person.

## The risk register

Each risk with its decision —mitigate, transfer, avoid, accept— and, when it is accepted, who accepted it and **until when**. A risk acceptance without a review date cannot be monitored: the engine says so. An acceptance past its date is a signal: someone has to decide again.

**The agent never accepts, closes or changes the decision on a risk**, nor suggests accepting it.
