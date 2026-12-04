---
name: assessment-record
description: "Las pruebas técnicas o psicotécnicas de una vacante: la misma prueba y el mismo umbral para todos los candidatos. Úsalo al revisar los resultados de pruebas de un proceso. Assessments, tests, thresholds."
---

# Las pruebas

`60-evaluacion/pruebas.*`: una fila por prueba presentada, con candidato, vacante, prueba, resultado, umbral y fecha.

| Lo que encuentra | Señal |
|---|---|
| Candidatos de una misma vacante con pruebas distintas o con umbrales distintos | `assessment_inconsistent` |

El umbral lo fija la organización antes de aplicar la prueba. El motor no suma resultados ni ordena por ellos.
