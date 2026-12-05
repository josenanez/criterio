---
name: rcsa-record
description: "La autoevaluación de riesgos y controles contra los eventos de pérdida: un control calificado efectivo con pérdidas después, y un riesgo con eventos que nadie evaluó. Úsalo al revisar la autoevaluación. RCSA, control self-assessment, loss events."
---

# La autoevaluación de riesgos y controles

`60-autoevaluacion/rcsa.*`: una fila por control evaluado, con el riesgo de la matriz, el control, su calificación (efectivo, requiere mejora, inefectivo) y la fecha de la calificación. Los eventos de pérdida son los de `30-eventos/`, cada uno con su riesgo.

| Lo que encuentra | Señal |
|---|---|
| Un control calificado efectivo cuando su riesgo tuvo eventos de pérdida después de la calificación | `rcsa_effective_despite_losses` |
| Un riesgo de la matriz con eventos de pérdida que la autoevaluación no evalúa | `rcsa_risk_unassessed` |

Un evento antes de la calificación, o un control que no se calificó efectivo, no es señal. Un riesgo que no está en la matriz ya es `loss_event_risk_unmapped`.

## Lo que no se hace

No se cambia la calificación de un control: se muestra contra lo que pasó. La calificación es de su dueño y del comité.
