---
name: problem-record
description: "Los incidentes que se repiten en un mismo servicio sin un problema que busque su causa raíz. Úsalo al revisar la gestión de problemas o un servicio con incidentes repetidos. Problem management, recurring incidents, root cause."
---

# Los incidentes que se repiten

De la exportación de incidentes de `20-servicio/` (incidente, servicio) y la de problemas (problema, incidente, causa): cada servicio con sus incidentes del periodo y cuántos están ligados a un problema.

Desde cuántos incidentes de un mismo servicio la política pide abrir un problema lo fija la organización en `methodology.recurrence_count`. Sin ese número no se compara.

| Lo que encuentra | Señal |
|---|---|
| Un servicio con `recurrence_count` incidentes o más en el periodo y ninguno ligado a un problema | `recurring_incidents_without_problem` |

El incidente mayor sin problema ya lo señala `incident-check`; esto mira los incidentes que, uno a uno, no son mayores y juntos sí dicen algo.

## Lo que no se hace

No se decide la causa ni se abre el problema: se muestra el servicio con sus incidentes y la persona decide.
