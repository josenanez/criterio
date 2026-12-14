# Criterio PMO · decisiones de diseño

Las decisiones de la PMO están en [las decisiones del repositorio](../../docs/decisions/). Esta página reúne lo que se exige a la familia en cada cambio.

<!-- eficiencia · generado por scripts/eficiencia.py desde eficiencia.json y el consumo medido; no se edita a mano -->
## La eficiencia, en cada cambio

Cada vez que se toca esta familia se mide su costo por comando contra la línea base, se ataca el comando más caro y se anota la palanca con el antes y el después. La puerta `scripts/eficiencia.py --check` falla si un comando cuesta más de 10 % sobre su línea base sin una razón escrita ([decisión 0039](../../docs/decisions/0039-la-eficiencia-en-cada-cambio-de-una-familia.md)).

Línea base del 2026-12-14: 28,19 M tokens por entidad, la suma de la mediana de sus 37 comandos medidos; la instalación es el 17 %.

Lo más caro: `portfolio-scan` 2.908 mil · `portfolio-setup` 1.818 mil · `pm-setup` 1.524 mil.

Ninguna palanca registrada desde la línea base.
<!-- /eficiencia -->
