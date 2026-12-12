---
name: continuity-record
description: "The continuity calendar and how each test —of the continuity plan, of the recovery plan and of each backup restore— is recorded in Amparo's record with its date and its result. Use it when processing `90-continuidad/` or reviewing the calendar in `00-referencia/`. Continuity tests, restore tests, calendar. Pruebas de continuidad, restauración, calendario."
---

# Continuity tests

## The calendar

The table in `00-referencia/calendario`: each test with its name, its type —**continuidad** (continuity), **recuperación** (recovery) or **restauración** (restore)—, the system or backup it covers and how many days apart it has to be done. The engine separates the restore tests: a backup that was never restored is not known to work.

## The record

```json
"tests": [
  {"test": "Core banking restore", "date": "2026-06-20", "result": "successful",
   "source": "90-continuidad/prueba-restauracion_core-bancario_2026-06-20.pdf, p. 2"}
]
```

- **`test`**: the test's name **as the calendar writes it**, so the engine can match it.
- **`date`**: the day the test was done, not the report's date.
- **`result`**: the one the report states, in its words —successful, with observations, failed—. A failed test counts as done; its result stays in the report for a person to decide.

**The agent never runs a test or a restore**, and never opens the backup: it processes the test report.
