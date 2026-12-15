---
name: working-time
description: "Las novedades de tiempo —horas extra, nocturnas y dominicales— y los topes de la ley y de la política. Úsalo al revisar las horas extra. Overtime, working time, weekly limit."
---

# Las horas extra

`80-nomina/novedades.*`: una fila por empleado, fecha, tipo de hora y cantidad. El tipo se traduce con la misma equivalencia de **payroll-concepts**. El tope es el más bajo entre el de la ley del país y el de la política (`payroll.overtime`).

| Lo que encuentra | Señal |
|---|---|
| Una semana o un día con más horas extra que su tope | `overtime_over_limit` |

## Lo que no se hace

No se juzga si la hora extra estaba autorizada: eso lo responde la organización.
