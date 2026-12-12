---
name: breach-response
description: "Detecting late and containing on purpose: how long the attacker was inside before detection, the scope of stolen data, a dated publication threat against the crisis committee's decision, and services restricted to contain against their continuity plan. Use it when reviewing an intrusion with data theft or extortion. Dwell time, exfiltration scope, extortion deadline, containment. Permanencia, robo de datos, extorsión, contención."
---

# Detecting late, containing on purpose

Everything comes from the incidents in Amparo's period record, extracted with **incident-record**, and from the continuity calendar in `00-referencia/`.

| What it finds | Signal |
|---|---|
| Between the first evidence of the intrusion and its detection more days passed than `incident.dwell_days` (30 by default) | `intrusion_dwell_over_threshold` |
| An incident with data theft whose categories and volume are still undetermined after `incident.scope_days` (10 by default) | `exfiltration_scope_undetermined` |
| A dated publication threat with no recorded crisis committee decision, or one recorded after the date, when the date is `incident.extortion_alert_days` (7 by default) away or has passed | `extortion_deadline_without_decision` |
| A service restricted or shut down to contain the incident that has no continuity plan in the calendar | `containment_without_continuity_plan` |

The scope is what the organization determined; without it, the notifications that depend on it cannot be made, which is why its absence is a signal.

## What is not done

Nothing is said about whether to pay or not, about what the committee should decide or about how much was taken: the engine shows what the record lacks, with its citation, and the decision belongs to the crisis committee.
