<picture><source media="(prefers-color-scheme: dark)" srcset="../../docs/img/marca/en/criterio-chro-oscuro.svg"><img src="../../docs/img/marca/en/criterio-chro-claro.svg" alt="Criterio CHRO · Talent" height="48"></picture>

# Mercedes · payroll

**Mercedes puts every payroll payment next to the country's law.**
You are accountable for payroll. She brings every salary against the minimum, every contribution against its rate and base, the social security filing against the payroll, overtime against its limit and premium, and benefits against what has accrued and their deadline, with the row and the rule behind each difference. She does not run or pay payroll: the person accountable for it decides.

<!-- agente:nombre · generado por scripts/familias.py; no se edita a mano -->
**The name.** Mercedes, from the Latin *merces, mercedis*, “the pay for a piece of work”. Every payroll payment against the country's law.
<!-- /agente:nombre -->

[Español](README.es.md) · `criterio-payroll` · Apache 2.0 · One instance per entity

**Status: tested, with the CHRO family.** The engine passes its self-test and its keyed material; with the agent, round 15 on Colombia, Ecuador, Peru and a control entity found 19 of 19 planted signals and none extra, at 2.2 M tokens per entity. It has not yet been tested on a real organisation's payroll. It only calculates with rules verified at their official source; the rest are reported as not processed, with their rule.

**This page stands on its own.** Mercedes works without the family's other agents. The family is in the [criterio-chro family](../../families/criterio-chro/README.md).

---

## What it is

| | |
|---|---|
| **Who it extends** | Whoever is accountable for the entity's payroll and social security |
| **What it works on** | **An entity's payroll**, period by period |
| **What it looks at** | The employee master, the payroll and time records, the social security filing and the benefit provisions |
| **Countries** | Colombia, Ecuador and Peru |
| **Cadence** | When new documents arrive, and once a week |
| **Instances** | One per entity |

## What it does

**What it does that is not done today: check every payment, contribution and benefit against its rule, every period**, instead of a sample at year end.

**What it can answer:** which salary is below the minimum, which contribution is not its rate on its base, who was paid after leaving, which payment went out twice, who is missing from the filing, which declared base is not the payroll's, which benefit is under-provisioned or was paid late, and which week went over the overtime limit.

<!-- chro:comandos · generado por scripts/familias.py; no se edita a mano -->
### The nine commands

> They are typed with the plugin prefix: `/criterio-payroll:` and autocomplete does the rest. It is the only form that resolves in a Claude Code session.

| Command | What it does |
|---|---|
| `/criterio-payroll:payroll-setup` | The configuration and the payroll items mapped |
| `/criterio-payroll:mercedes` | Whatever you need, in your own words: Mercedes picks the command that does it and runs it |
| `/criterio-payroll:payroll-scan` | The period's payroll reviewed |
| `/criterio-payroll:payroll-check` | Every payroll payment against its rule |
| `/criterio-payroll:filing-check` | The filing against the payroll |
| `/criterio-payroll:benefits-check` | Benefits against what has accrued and their deadline |
| `/criterio-payroll:overtime-check` | Overtime against its limit and premium |
| `/criterio-payroll:payroll-wake` | What is due today in payroll |
| `/criterio-payroll:share-findings` | A summary with no data, only on a yes |
<!-- /chro:comandos -->

`payroll-setup` goes first because the others need it, and `payroll-wake` is the one you put on a clock.

<!-- chro:skills · generado por scripts/familias.py; no se edita a mano -->
### The six skills

They load on their own when the subject comes up. They are the knowledge the commands share, and they are consulted like a manual.

| Skill | What it encapsulates | Whose it is |
|---|---|---|
| `benefits-provisions` | The benefit provisions and each one's payment date | Own |
| `employee-master` | The employee master: each person's salary, hours, start date, leaving date and pension system | Own |
| `payroll-concepts` | What each payroll item is —base pay, contribution, overtime, benefit—: the engine proposes and the person confirms; what is not recognised stays out of the calculation | Own |
| `payroll-intake` | The payroll folder: the employee master, the period's payroll, the time records and the provisions in `80-nomina/`, and the filing in `90-aportes/`, with their columns | Own |
| `social-security-filing` | The country's social security filing —PILA, IESS or PLAME— with each employee's days and base | Own |
| `working-time` | The time records —overtime, night and Sunday hours— and the policy's limits | Own |
<!-- /chro:skills -->

### And what it is not for

- **It does not run or pay payroll, correct an amount or submit the filing.**
- **It does not calculate with an unverified rule.** Every rule in `scripts/nomina.json` carries its legal source, its link and its status.
- **It does not guess what a payroll item is**: it proposes and the person confirms.

And one to say out loud: **your documents are processed on the AI platform's infrastructure**, not only on your computer. A payroll carries salaries and personal data: confirm it is admissible under your data policy before pointing it at that folder. Full disclaimer in [DISCLAIMER.md](../../DISCLAIMER.md), terms in [TERMS.md](../../TERMS.md).

## Installation and setup

```
/plugin marketplace add josenanez/criterio
/plugin install criterio-payroll@criterio
/criterio-payroll:payroll-setup
```

`/criterio-payroll:payroll-setup` looks at the entity's talent folder, recognises the payroll tables, proposes what each payroll item is for you to confirm and shows the first result.

## Tests

[`scripts/talento.py`](scripts/talento.py), with the standard library, does all the calculation. It lives in `criterio-roles` and is copied to `criterio-payroll`; `scripts/sincronizar.py --check` fails if the copy drifts.

```
python3 scripts/talento.py selftest
```
