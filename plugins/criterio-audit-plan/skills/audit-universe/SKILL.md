---
name: audit-universe
description: "El universo auditable contra la matriz de riesgos: cada riesgo con una unidad que el universo tenga, para que ningún riesgo quede fuera de cualquier plan. Úsalo al revisar la completitud del universo auditable. Audit universe, risk matrix, coverage."
---

# El universo auditable contra la matriz de riesgos

`10-plan/`: el universo auditable, una fila por unidad con su código y su nombre, y la matriz de riesgos, una fila por riesgo con la unidad a la que pertenece.

| Lo que encuentra | Señal |
|---|---|
| Un riesgo de la matriz asignado a una unidad que el universo auditable no tiene | `risk_unit_not_in_universe` |

Una unidad se reconoce por su código o por su nombre.

## Lo que no se hace

No se agrega una unidad al universo ni se reasigna un riesgo: eso es de la jefatura de auditoría y del comité.
