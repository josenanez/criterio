---
name: capex-record
description: "La inversión del año: cada proyecto de inversión con lo aprobado y lo ejecutado, y el acta que aprueba un valor adicional. Úsalo al revisar la ejecución de la inversión contra el presupuesto. Capex, approved vs executed investment."
---

# La inversión

`presupuesto-<año>/50-inversion/`: una fila por proyecto de inversión, con su código, su nombre, lo aprobado, lo ejecutado al corte y, si lo hay, el acta que aprueba un valor adicional.

| Lo que encuentra | Señal |
|---|---|
| Un proyecto que ejecutó más de lo aprobado, sin un acta que apruebe la diferencia | `capex_over_approved` |
| Un proyecto con ejecución y sin valor aprobado ni acta | `capex_without_approval` |

## Lo que no se hace

No se decide si un proyecto sigue, se amplía o se cancela: eso es del comité. El código compara lo ejecutado con lo aprobado.
