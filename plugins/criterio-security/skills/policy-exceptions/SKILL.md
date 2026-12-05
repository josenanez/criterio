---
name: policy-exceptions
description: "Las excepciones a los controles de seguridad: cada una con su control, su responsable, quién la aprobó, su vencimiento y su control compensatorio. Úsalo al revisar las excepciones vigentes. Security policy exceptions, expiry, approval."
---

# Las excepciones a los controles

`10-controles/excepciones.*`: una fila por excepción, con su código, el control del Anexo A al que se exceptúa, el responsable, quién la aprobó, la fecha en que vence, su estado (vigente o cerrada) y el control compensatorio, si lo hay.

| Lo que encuentra | Señal |
|---|---|
| Una excepción vigente después de su vencimiento | `exception_expired` |
| Una excepción vigente sin quién la aprobó | `exception_without_approval` |
| Una excepción vigente sin responsable | `exception_without_owner` |

Una excepción cerrada no es señal, aunque haya vencido.

## Lo que no se hace

No se decide si una excepción se renueva ni si el control compensatorio basta: eso es del dueño del riesgo.
