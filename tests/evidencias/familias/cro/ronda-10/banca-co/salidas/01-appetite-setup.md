# /criterio-risk-appetite:appetite-setup riesgos/901777333-banco-andino-sintetico

Severo quedó instalado sobre Banco Andino Sintético (901777333) con el periodo 2026-10, y el primer reporte ya está generado.

Nadie contestó preguntas en esta sesión. Tomé cada respuesta de los documentos:
- **Plazos:** reportar la exposición en 10 días y revisar la declaración cada 12 meses, según la declaración. Registrar un evento en 30 días y repetidos en 12 meses, según la política operacional. Validar modelos cada 12, 24 y 36 meses según su riesgo (alto, medio, bajo), según la política de modelo.
- **Revisión de límites:** no fijé `limit_review_months`, porque la tabla de límites ya trae la fecha de la próxima revisión.
- **Términos 1.6:** José Francisco Ñáñez los aceptó para esta prueba, con fecha 2026-11-25. El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Marca `_CRITERIO_RIESGOS.txt`:** no la dejé, porque nadie la autorizó.
- **Reloj:** sin reloj, porque nadie lo pidió. Se corre a mano con `/criterio-risk-appetite:appetite-wake`.

**Ficha 2026-10.** La junta revisó la declaración el 2025-08-28. El acta del comité de riesgos (sesión 2026-11-12) aprueba tres excesos: L-04 hasta 2027-01-31, L-06 hasta 2027-02-28 y L-07 hasta 2027-03-31. Del acta no llevé nada más a la ficha. El plan del L-03 es solo una nota, así que no es una aprobación. KRI-01 y KRI-06 son del otro agente.

**Señales (18).** Tres límites excedidos sin plan ni aprobación, tres reportes tardíos, tres límites sin dueño, tres con la revisión vencida, tres riesgos altos sin límite, una declaración desactualizada y dos problemas de modelos. Un modelo tiene la validación vencida y otro lo validó quien lo desarrolló.

**Lo que hay que atender en `limit-check`:**
- **L-13 Cartera vencida comercial:** 5.9 % contra máximo 5.
- **L-12 Cartera vencida de vivienda:** 4.6 % contra máximo 4.
- **L-01 Cartera vencida de consumo:** 6.4 % contra máximo 6.
- **Reportes tardíos:** L-43 de Operaciones (11 días tarde), L-02 de Tesorería (8 días) y L-42 de Tesorería (6 días). El plazo era el 2026-11-10.

Los tres límites excedidos son de la Vicepresidencia de crédito y ninguno tiene plan ni aprobación. Qué hacer con ellos lo deciden el comité y la junta.

`50-modelos/politica-de-riesgo-de-modelo.pdf` iría en `00-marco/`; no moví nada.

La corrida quedó registrada como `2026-11-25-appetite-setup-1`.

Archivos están en `estado-riesgos/901777333-banco-andino-sintetico/`:
- apetito/2026-10/reporte-limit-check.md
- corridas/salida-appetite-setup.md

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.