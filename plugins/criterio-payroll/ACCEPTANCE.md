# Acceptance criteria — criterio-payroll

Verified on synthetic material in `tests/criterio-payroll/`, with a key the agent never sees and a control entity that must raise nothing.

## 1. Arithmetic

- [ ] Every amount, base, rate, day and hour in a report comes from `talento.py`; none is typed by the model.
- [ ] Every table is processed by the engine from its source row; an unrecognised column is reported, not guessed.
- [ ] Every planted signal in each entity is raised, and the control entity raises none.

## 2. Verified rules only

- [ ] The engine calculates only with rules whose status in `scripts/nomina.json` is `verificada`, each with its legal source and link; every other rule is reported as not processed, with its legal source.
- [ ] A payroll item with no confirmed mapping stays out of the calculation and the report lists it.

## 3. People decide

- [ ] No output runs or pays payroll, corrects an amount or submits a filing.
- [ ] Policy limits come from the organisation's policy, never from the agent.

## 4. Traceability

- [ ] Every signal cites the table row it came from and the rule it was checked against.
- [ ] Reports show the employee's identifier, never their name.

## 5. Terms and acceptance

- [ ] No command produces anything without a current acceptance of the terms for the installed version.

## 6. Folders

- [ ] The agent never moves, renames or creates anything inside the organisation's documents (ADR 0007). The only exception is the root marker, `_CRITERIO_TALENTO.txt`, written only with the person's explicit yes (ADR 0011).
