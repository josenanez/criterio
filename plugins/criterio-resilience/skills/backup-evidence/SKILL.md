---
name: backup-evidence
description: "Los respaldos de cada sistema contra el punto de recuperación (RPO) de su análisis de impacto: el tiempo más largo sin un respaldo exitoso. Úsalo al revisar la bitácora de respaldos o el análisis de impacto. Backups, RPO, business impact analysis."
---

# Los respaldos contra el RPO

En `90-continuidad/`:

| Archivo | Qué es | Columnas |
|---|---|---|
| `bia.*` | El análisis de impacto: cuánto dato puede perder cada sistema | sistema, rpo_horas; rto_horas |
| `respaldos.*` | La bitácora de la herramienta de respaldo | sistema, fecha, resultado; hora |

Entre dos respaldos exitosos de un sistema no puede pasar más que su RPO, ni entre el último y el día del corte. El motor no abre los respaldos: procesa la bitácora.

| Lo que encuentra | Señal |
|---|---|
| Un sistema que pasó más horas que su RPO sin un respaldo exitoso, o sin ninguno en la bitácora | `backup_gap_over_rpo` |

La prueba de restauración la sigue `continuity-tests`.

## Lo que no se hace

No se fija el RPO de un sistema: lo dice el análisis de impacto de la organización.
