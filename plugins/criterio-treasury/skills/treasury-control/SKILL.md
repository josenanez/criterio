---
name: treasury-control
description: "Cash against its minimum and its forecast, payments against their approvers and the signature matrix, FX exposure against its limit, and debt against its maturity and its covenants. Use it when reviewing the cash position, the payment schedule or the debt. Treasury, cash position, payment approvals, covenants. Tesorería, posición de caja, covenants."
---

# The treasury against its policy

The engine calculates everything on tables; nothing is extracted to the record.

- **Cash:** the last statement balance of each account in `<periodo>/20-bancos/`, against the policy's minimum (`caja_minima`, by account and `consolidado`) and against the projected balance in `60-tesoreria/flujo-proyectado`. A variance larger than `cash_forecast_pct` is `cash_vs_forecast`; a balance below the minimum, `cash_below_minimum`.
- **FX exposure:** the accounts in another currency, according to `treasury.currencies`, converted at the policy's `tasa`; above `limite_exposicion` it is `fx_exposure_over_limit`. Without a rate it is not calculated and the report says so.
- **Payments:** each payment in `60-tesoreria/programa-pagos` requires the approvals the policy sets for its amount (`aprobadores`, from an amount). With fewer it is `payment_without_approval`. Whoever approves above their amount in `matriz-firmas`, or is not in it, is `signatory_without_authority`.
- **Debt:** each obligation or investment in `registro-deuda` maturing within `maturity_days` is `maturity_near`. Each covenant in `covenants` is calculated with the balances of the period's trial balance —the one Clara closes—: numerator and denominator by account prefixes, in absolute value. Crossing the limit or being less than `covenant_margin_pct` from it is `covenant_at_risk`.

The policy, the matrix and the covenants belong to the organization. Áurea does not propose them as a rule, does not move money and does not recommend an investment, a financing or a hedge.
