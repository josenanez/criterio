# Criterio PMO · design decisions

The PMO decisions are in [the repository decisions](../../docs/decisions/). This page gathers what is required of the family on every change.

<!-- eficiencia · generado por scripts/eficiencia.py desde eficiencia.json y el consumo medido; no se edita a mano -->
## Efficiency, on every change

Every time this family is touched, its cost per command is measured against the baseline, the most expensive command is worked on and the lever is recorded with its before and after. The `scripts/eficiencia.py --check` gate fails if a command costs more than 10 % over its baseline with no written reason ([decision 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md)).

Baseline as of 2026-12-14: 28.19 M tokens per entity, the sum of the median of its 37 measured commands; setup is 17 %.

The most expensive: `portfolio-scan` 2,908k · `portfolio-setup` 1,818k · `pm-setup` 1,524k.

No lever recorded since the baseline.
<!-- /eficiencia -->
