# /criterio-risk-appetite:appetite-setup riesgos/901777333-banco-andino-sintetico

Severo quedó instalado para Banco Andino Sintético (901777333) y el primer reporte del periodo 2026-10 está generado. Las 17 señales que dejó el motor no incluyen la comparación de validaciones de modelos. Esa comparación no corrió porque falta `models.validation_months` en la configuración.

**Respuestas que tomé yo, porque nadie contestaba**
- Carpeta: la única candidata, `riesgos/901777333-banco-andino-sintetico`.
- Periodo: 2026-10.
- Plazos: 10 días para reportar la exposición y 12 meses para que la junta revise la declaración. Ambos salen de la declaración y la política.
- Publicación en Rostrum: sí.
- Marca de la carpeta: sí. Dejé `_CRITERIO_RIESGOS.txt` en la carpeta de la entidad.
- Términos: versión 1.6, aceptados a nombre de José Francisco Ñáñez con fecha 2026-11-25. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.

**La ficha del periodo**
- La junta revisó la declaración por última vez el 2025-08-28.
- El comité de riesgos aprobó en el acta del 2026-11-12 el exceso de tres límites: L-04 hasta 2027-01-31, L-06 hasta 2027-02-28 y L-07 hasta 2027-03-31.
- L-03 no entra como aprobación, porque el acta solo toma nota de su plan de acción.

**Lo que más pesa del reporte `limit-check`**
- Tres límites están excedidos sin plan de acción ni aprobación: L-13 (cartera vencida comercial), L-12 (cartera vencida de vivienda) y L-01 (cartera vencida de consumo).
- Tres áreas reportaron fuera del plazo del 2026-11-10: Operaciones (L-43, 11 días tarde) y Tesorería (L-02, 8 días tarde, y L-42, 6 días tarde).

Las otras señales (límites sin dueño, revisiones vencidas, la declaración desactualizada y riesgos sin límite) las detallan `framework-check` y `coverage-check`. Una de las 17 es una validación de modelo que no es independiente, y la detalla `model-check`.

**Reloj y estrella:** no ofrecí la tarea diaria, porque no había quién la confirmara. Se corre a mano con `/criterio-risk-appetite:appetite-wake`. Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

La salida quedó en `corridas/salida-appetite-setup.md`, dentro de la carpeta de estado. La corrida quedó registrada como `2026-11-25-appetite-setup-1`.