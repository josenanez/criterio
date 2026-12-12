---
name: collection-management
description: "La gestión de cobranza: cada promesa de pago contra lo que se pagó y cada contacto contra el horario y la frecuencia que fija la política de la organización. Úsalo al revisar gestiones de cobro, promesas incumplidas o contactos fuera de horario o demasiado frecuentes. Collections management, promises to pay, contact limits."
---

# La gestión de cobranza

`<AAAA-MM>/60-tesoreria/recaudo/gestiones.*`: una fila por gestión, con fecha, hora, tercero, canal, resultado y, si hubo promesa, promesa_fecha y promesa_valor.

Los límites de contacto los fija la organización en su política de tesorería, con la ley de su país (en Colombia, la Ley 2300 de 2023):

| Concepto | Valor |
|---|---|
| `cobranza_hora_inicio`, `cobranza_hora_fin` | El horario permitido, en horas (7 y 19 son 7:00 y 19:00) |
| `cobranza_contactos_semana` | Cuántas gestiones puede recibir un mismo deudor en una semana |

| Lo que encuentra | Señal |
|---|---|
| Una promesa vencida y lo pagado entre la gestión y la fecha prometida no la cubre | `promise_broken` |
| Una gestión fuera del horario de la política, o en domingo | `contact_outside_hours` |
| Un deudor con más gestiones en una semana de las que permite la política | `contact_too_frequent` |

Sin horario ni límite en la política, las gestiones no se comparan y el reporte lo dice. El código no interpreta la ley: compara contra lo que la organización escribió.

## Lo que no se hace

No se contacta a nadie ni se propone un acuerdo de pago: Áurea muestra la gestión con su cita y la persona decide.
