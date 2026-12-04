---
name: benefits-realization
description: "Cómo se llevan a la ficha los beneficios de un caso de negocio —cada uno con su meta, su fecha y lo medido después— y cuándo un beneficio está vencido sin medición o por debajo de su meta. Úsalo al procesar un caso de negocio, una medición de beneficios o al revisar si un proyecto entregó lo que prometió. Benefits realization, business case, value tracking."
---

# Los beneficios del caso de negocio

En la ficha del proyecto, `benefits` es una lista; cada beneficio lleva, cada campo con su cita (`value`, `source`, `source_date`, `state`):

| Campo | De dónde sale |
|---|---|
| `benefit` | El nombre del beneficio, como lo escribe el caso de negocio |
| `target` | La meta, un número, del caso de negocio |
| `due` | La fecha en que el beneficio debía lograrse |
| `actual` | Lo medido, del último documento de medición; `not_found` si ninguno lo mide |

`compute` compara cada beneficio con la fecha del corte:

| Lo que encuentra | Señal |
|---|---|
| Un beneficio vencido sin medición | `benefit_unmeasured` |
| Un beneficio medido por debajo de su meta | `benefit_below_target` |

Un beneficio que el caso de negocio describe sin una meta medible se registra con `target` en `not_found`, y se dice: no se le inventa una meta.

## Lo que no se hace

No se juzga si la meta era razonable ni se recalcula el caso de negocio. La decisión sobre el proyecto es de la persona.
