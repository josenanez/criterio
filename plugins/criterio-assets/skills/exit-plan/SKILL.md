---
name: exit-plan
description: "Los proveedores críticos de tecnología con su plan de salida y la última vez que se probó. Úsalo al revisar la tercerización de servicios críticos o un proveedor sin plan de salida. Exit plans, outsourcing, critical vendors."
---

# Los planes de salida

`40-proveedores/planes-salida.*`: una fila por proveedor, con proveedor, servicio, critico (sí o no), plan (el documento del plan de salida) y probado (la fecha de la última prueba).

Cada cuántos meses se prueba un plan lo fija la organización en `methodology.exit_test_months`, con la norma de tercerización de su supervisor.

| Lo que encuentra | Señal |
|---|---|
| Un proveedor crítico sin plan de salida, o con un plan sin probar en el plazo | `vendor_without_exit_plan` |

## Lo que no se hace

No se juzga si el plan sirve ni si un proveedor es crítico: lo dice la organización, y el código compara.
