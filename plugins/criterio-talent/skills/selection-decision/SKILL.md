---
name: selection-decision
description: "El acta de cada decisión de selección: quién decidió y con qué evidencia, y la respuesta a cada candidato cuando la vacante se cierra. Úsalo al cerrar una vacante o al revisar candidatos sin respuesta. Selection decision, candidate response."
---

# La decisión y la respuesta

`60-evaluacion/decisiones.*`: una fila por vacante decidida, con vacante, decide (quién), candidato, fecha y evidencia (el acta o el documento que la soporta). El estado de cada postulación sale de la exportación del ATS.

| Lo que encuentra | Señal |
|---|---|
| Una vacante cerrada sin registro de quién decidió | `decision_without_record` |
| Un candidato de una vacante cerrada hace más de `selection.answer_days` días cuya postulación sigue abierta | `candidate_not_answered` |

La decisión es de la persona: el motor solo comprueba que quedó registrada y que cada candidato recibió respuesta.
