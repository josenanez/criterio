---
name: benefits-provisions
description: "Las provisiones de las prestaciones y la fecha de pago de cada una: prima y cesantías en Colombia, décimos y fondos de reserva en Ecuador, CTS y gratificación en Perú. Úsalo al revisar las prestaciones. Benefit provisions, accruals, payment deadlines."
---

# Las prestaciones

`80-nomina/provisiones.*`: una fila por empleado y prestación, con el saldo provisionado al cierre del periodo. El pago de cada prestación sale de la nómina, con su fecha de pago.

Solo se calcula la prestación cuya regla está verificada en su fuente oficial; las demás quedan como no procesadas, con su norma.

| Lo que encuentra | Señal |
|---|---|
| Lo provisionado es menos que lo causado | `benefit_underprovisioned` |
| La prestación no se pagó o se pagó después de su fecha límite | `benefit_paid_late` |

## Lo que no se hace

No se liquida la prestación de quien se retira: va en su liquidación y no se compara con la provisión.
