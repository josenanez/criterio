---
name: regulator-requests
description: "Los requerimientos del supervisor con el plazo que da cada uno: los vencidos sin respuesta y los respondidos tarde. Úsalo al hacer seguimiento a lo que pide el supervisor. Supervisor requests, response deadlines."
---

# Los requerimientos del supervisor

`30-seguimiento/requerimientos.*`: una fila por requerimiento, con su código, el supervisor, el tema, la fecha en que se recibió, el plazo que dio el supervisor y la fecha en que se respondió.

| Lo que encuentra | Señal |
|---|---|
| Un requerimiento sin respuesta después de su plazo | `supervisor_request_overdue` |
| Un requerimiento respondido después de su plazo | `supervisor_response_late` |

El plazo es el que da el supervisor en cada requerimiento; no se calcula.

## Lo que no se hace

No se redacta la respuesta al supervisor ni se pide una prórroga: eso es del área responsable.
