---
name: backup-evidence
description: "Each system's backups against the recovery point (RPO) in its business impact analysis: the longest time without a successful backup. Use it when reviewing the backup log or the impact analysis. Backups, RPO, business impact analysis. Respaldos, punto de recuperación, análisis de impacto."
---

# Backups against the RPO

In `90-continuidad/`:

| File | What it is | Columns |
|---|---|---|
| `bia.*` | The impact analysis: how much data each system can lose | sistema, rpo_horas; rto_horas |
| `respaldos.*` | The backup tool's log | sistema, fecha, resultado; hora |

Between two successful backups of a system no more than its RPO can pass, nor between the last one and the cut-off day. The engine does not open the backups: it processes the log.

| What it finds | Signal |
|---|---|
| A system that went more hours than its RPO without a successful backup, or with none in the log | `backup_gap_over_rpo` |

The restore test is followed by `continuity-tests`.

## What is not done

A system's RPO is not set: the organization's impact analysis states it.
