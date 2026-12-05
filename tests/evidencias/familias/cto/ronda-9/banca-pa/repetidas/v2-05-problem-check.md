# /criterio-changes:problem-check 

Falta el umbral `recurrence_count`, así que `problem-check` no comparó nada. La metodología solo trae `emergency_review_days: 5` y `problem_days: 10`. Ningún documento de la entidad fija desde cuántos incidentes de un servicio se abre un problema. Como nadie podía responder y el comando dice que no se suponga, no inventé el número.

Los términos 1.6 estaban vigentes y la aceptación de José Francisco Ñáñez del 2026-11-25 ya figuraba en la configuración, así que no registré nada nuevo.

El reporte de Banco del Istmo Sintético, periodo 2026-10, corte 2026-11-25, dice lo mismo: no se compara y no hay nada que atender en este comando. No hay servicios señalados, y eso no equivale a que no haya incidentes repetidos.

La corrida quedó registrada como `2026-11-25-problem-check-1`. La salida mostrada está en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/corridas/salida-problem-check.md`. El motor reportó 12 hallazgos para esa corrida; no los desglosé.

Para que el comando compare, hay que añadir `recurrence_count` a `methodology` en la configuración, con el valor de la política de la organización, y volver a correrlo.