---
name: expense-record
description: "Los gastos de viaje de la oficina contra los topes de la política de viajes y contra su soporte. Úsalo al legalizar los gastos de un viaje. Travel expenses, policy limits, receipts."
---

# Los gastos de viaje

`30-viajes/gastos.*`: una fila por gasto, con su código, el viaje, la fecha, el concepto (alojamiento, alimentación, transporte), el valor y el soporte. Los topes por concepto los fija la política de viajes de la organización en `expenses.limits`; un concepto sin tope no se compara.

| Lo que encuentra | Señal |
|---|---|
| Un gasto por encima del tope de su concepto en la política | `expense_over_policy` |
| Un gasto sin soporte | `expense_without_receipt` |

## Lo que no se hace

No se aprueba ni se rechaza un gasto: eso es de quien legaliza.
