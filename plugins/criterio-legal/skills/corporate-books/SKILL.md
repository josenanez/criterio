---
name: corporate-books
description: "Las actas de junta directiva y de asamblea: el quórum que piden los estatutos contra la asistencia, y las reformas que se inscriben contra su inscripción en el registro mercantil. Úsalo al revisar el libro de actas o una reforma estatutaria. Corporate minutes, quorum, company registry filings."
---

# Los libros societarios

`70-societario/actas.*`: una fila por acta, con acta, organo, fecha, quorum_requerido y asistencia (en porcentaje), decision, requiere_inscripcion (sí o no) e inscrita (la fecha de inscripción).

| Lo que encuentra | Señal |
|---|---|
| Un acta con menos asistencia que el quórum que piden los estatutos | `minutes_without_quorum` |
| Una decisión que se inscribe y no está inscrita después de `registration_days` (30 por defecto) | `reform_not_registered` |

El quórum lo dicen los estatutos de la organización y se registra en cada acta; el código no lo deduce de la ley.

## Lo que no se hace

No se juzga la validez de una decisión: se muestra lo que el acta dice contra lo que piden los estatutos y la persona decide.
