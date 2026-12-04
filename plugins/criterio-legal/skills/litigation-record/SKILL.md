---
name: litigation-record
description: "Los procesos judiciales y administrativos de la entidad: la próxima actuación de cada uno contra el día, lo calificado contra lo provisionado y el abogado responsable. Úsalo al revisar el registro de procesos, una actuación que vence o un proceso sin provisión. Litigation register, court deadlines, legal provisions."
---

# Los procesos

`60-procesos/procesos.*`: una fila por proceso, con radicado, despacho, tipo, etapa, pretension, calificacion, provision, proxima_actuacion, fecha_proxima y responsable. Es el registro que la organización lleva, o la exportación de su software de procesos; la consulta pública de procesos de cada país sirve para mantenerlo al día, y el agente no la consulta por su cuenta.

| Lo que encuentra | Señal |
|---|---|
| Una próxima actuación con fecha pasada, sin actualizar el registro | `litigation_deadline_missed` |
| Una próxima actuación dentro de `litigation_warning_days` (15 por defecto) | `litigation_deadline_near` |
| Un proceso calificado como lo que la política provisiona (`litigation.provision_for`, por defecto «probable») y sin provisión | `litigation_without_provision` |
| Un proceso sin abogado responsable | `litigation_without_owner` |

Los procesos terminados o archivados no se revisan.

## Lo que no se hace

No se califica un proceso ni se calcula la provisión: son de quien lo lleva y de la contabilidad. Sin opinión jurídica.
