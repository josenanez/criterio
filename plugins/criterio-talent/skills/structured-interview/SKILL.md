---
name: structured-interview
description: "La entrevista estructurada: la guía de cada vacante, con sus preguntas por requisito definidas antes, y lo que se registró de cada candidato contra esa guía. Úsalo al revisar entrevistas, al armar la guía o cuando una pregunta toca un dato protegido. Structured interview, interview guide, protected questions."
---

# La entrevista estructurada

En `60-evaluacion/`:

| Archivo | Qué es | Columnas |
|---|---|---|
| `guia-entrevista.*` | Las preguntas de cada vacante, por requisito, definidas antes de entrevistar | vacante, requisito, pregunta; evidencia_esperada |
| `entrevistas.*` | Lo que se registró de cada candidato, pregunta por pregunta | candidato, vacante, pregunta; requisito, evidencia, fecha, entrevistador |

| Lo que encuentra | Señal |
|---|---|
| Una pregunta de la guía o de una entrevista sobre un dato protegido por la ley del país o prohibido por la política | `interview_protected_question` |
| Una vacante con entrevistas y sin guía | `interview_without_guide` |
| Preguntas a un candidato que no están en la guía | `interview_off_guide` |
| Un requisito esencial del perfil sin evidencia registrada en la entrevista de un candidato | `interview_requirement_missing` |

Los datos protegidos son los mismos de la prueba de lenguaje de los perfiles: los de la ley de cada país, con su artículo, y los que la política prohíbe pedir.

## Lo que no se hace

No se califica la respuesta ni se compara a un candidato con otro: se comprueba que a todos se les preguntó lo mismo y que cada requisito tiene su evidencia.
