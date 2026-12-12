---
name: receivables-aging
description: "La cartera por edades contra la política de crédito: cada cliente contra su cupo y cada factura vencida contra los días de mora que piden gestión. Úsalo al revisar la cartera al corte, un cliente sobre su cupo o una factura vencida sin gestión. Accounts receivable aging, credit limits, overdue."
---

# La cartera contra la política de crédito

`<AAAA-MM>/60-tesoreria/recaudo/cartera.*`: una fila por documento con saldo al corte, con documento, tercero, valor y vencimiento.

La política de tesorería (`00-referencia/politica-tesoreria.*`, una fila por regla: concepto, referencia, valor) trae:

| Concepto | Referencia | Valor |
|---|---|---|
| `cupo` | la identificación del cliente | el cupo aprobado |
| `dias_mora_gestion` | — | los días de mora después de los cuales una factura debe tener gestión de cobro |

| Lo que encuentra | Señal |
|---|---|
| Un cliente cuyo saldo pasa su cupo | `customer_over_limit` |
| Una factura con más mora que `dias_mora_gestion` y sin gestión registrada desde su vencimiento | `overdue_without_action` |

El reporte muestra la cartera en tramos: al día, 1–30, 31–60, 61–90 y más de 90 días de mora.

## Lo que no se hace

No se calcula la provisión ni se califica al cliente: eso lo define el modelo de la organización y lo decide una persona.
