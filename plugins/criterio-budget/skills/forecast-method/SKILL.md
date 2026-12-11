---
name: forecast-method
description: "The two year-end forecasts the engine calculates —at run rate and at plan—, their assumptions, how they compare with the area's forecast and when a forecast is stale. Use it when preparing the forecast or explaining why an area exceeds what was approved. Year-end forecast, run-rate, assumptions. Proyección al cierre del año."
---

# The year-end forecast

Three figures by area and line, each with its assumption written next to it:

| Forecast | Assumption |
|---|---|
| **The area's** | The most recent one in `30-proyecciones/`, with its date in the name; the one submitted by whoever answers for the line |
| **At run rate** | Actuals plus the greater of the monthly average times the remaining months and what is committed |
| **At plan** | Actuals plus what remains of the approved amount according to its monthly distribution |

**None is correct by definition.** The run rate assumes the year continues as it is going; the plan, that what remains is spent as approved. Which one to use is a person's decision; the report leaves the assumptions written so they can take it.

## The signals

- `forecast_over_approved`: the area's forecast —or, if the area did not submit one, the run-rate one— exceeds what was approved for the year.
- `forecast_stale`: the area's forecast is older than `forecast_stale_days` (45 by default).
- `budget_version_mismatch`: a forecast or a report uses a budget version other than the approved one.
