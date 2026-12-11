---
name: close-checklist
description: "The close checklist: the column model, how each task is proven with its support, the calendar in business days and the recommended checklist by industry as a draft. Use it when loading or reviewing the checklist, explaining why a task marked done has no evidence or recommending one. Month-end close checklist, evidence, critical path. Checklist del cierre, evidencia, ruta crítica."
---

# The close checklist

## The model

A sheet in `00-referencia/checklist-cierre.xlsx` (or `.csv`) with these columns:

| Column | What it carries | Required |
|---|---|---|
| `id` | The task's unique identifier, for example `C-07` | Yes |
| `tarea` | What is done | Yes |
| `area` | Accounting, treasury, taxes, payroll… | No |
| `responsable` | A person, not an area | Yes |
| `dia_limite` | The close business day it is due (`D+3`) or a date | Yes |
| `depende_de` | Ids of the tasks that must come first | No |
| `evidencia_esperada` | Which document proves it | No |
| `criticidad` | High, medium or low | No (medium) |
| `estado` | What the team declares: done, in progress, pending | No |

`D+3` is the third business day after month end, without Saturdays, Sundays or the holidays in `holidays` in the configuration.

## When a task is done

**When a support proves it**: a file in `<YYYY-MM>/40-soportes/` whose name starts with the task id (`C-07-conciliacion-firmada.pdf`). The `estado` column saying done does not close it: it stays *done without evidence* and `close_task_done_without_evidence` is raised. A task without evidence after its due day is `close_task_overdue`; one waiting for another without evidence stays *blocked by another*.

Progress is calculated with evidence and as declared, both weighted by criticality (high 3, medium 2, low 1), and the critical path is the longest chain of tasks without evidence following their dependencies.

## The recommended checklist

If the organization has none, Clara offers the one in `references/checklist-recomendado.csv`: the tasks common to any close and those of each test industry —banking, credit cooperatives, retail and mining—. **It is a draft**: it is not a rule and no rule requires it. It is turned on with `checklist.source: "recomendado"` and `checklist.industry` in the configuration, and until a person approves it (`checklist.approved: true`) the report says so. Owners come by role; the person changes them to names.
