# /criterio-risk-appetite:appetite-setup riesgos/96845678-0-aseguradora-de-los-andes-sintetica

Severo quedó instalado sobre Aseguradora de los Andes Sintética (96845678-0, CL), y la primera corrida del periodo 2026-10 dio 13 señales. Nadie respondió preguntas, así que tomé las respuestas sugeridas de los documentos.

**Instalación**
- **Configuración y términos:** la configuración está en `.criterio/apetito/96845678-0/config.json`. Registré los términos 1.6 a nombre de José Francisco Ñáñez, con fecha 2026-11-25. El comprobante en Markdown y PDF quedó en `.criterio/terminos/`.
- **Plazos:** reporte de exposición a 10 días y revisión de la declaración cada 12 meses, según la declaración. Registro de eventos a 30 días y ventana de recurrencia de 12 meses, según la política. El marco no fija cada cuántos meses se revisa un límite, así que el motor usa los 12 de la declaración.
- **Marca de carpeta:** dejé `_CRITERIO_RIESGOS.txt` en la carpeta de riesgos, con el sí sugerido.
- **Ficha 2026-10:**
  - **Declaración:** revisada por la junta el 2025-08-28.
  - **Excesos aprobados:** el acta del 2026-11-12 aprueba los excesos de L-04, L-06 y L-07. En L-03 el comité solo toma nota del plan, y no lo registré como aprobación.
- **Reloj:** quedó sin tarea programada. Se corre a mano con `/criterio-risk-appetite:appetite-wake`.

**Lo que hay que atender (limit-check)**
- **Sin plan ni aprobación:** L-12, cartera vencida de vivienda, está en 4.6 % con máximo de 4 %. L-01, cartera vencida de consumo, está en 6.4 % con máximo de 6 %.
- **Reportes tardíos:** Tesorería reportó L-02 el 2026-11-18, 8 días después del plazo, y L-42 el 2026-11-16, 6 días después. El plazo vencía el 2026-11-10.
- **Otras señales:** el cálculo trae además riesgos sin límite, declaración vencida, límites sin dueño o con revisión vencida, y un modelo sin dueño o sin validación independiente. Esas no están en este reporte, que cubre solo `limit-check`.
- **Modelos:** `50-modelos/` no se pudo comparar, porque la configuración no trae `models.validation_months`.

La corrida quedó registrada como `2026-11-25-appetite-setup-1`, con lo mostrado guardado en `corridas/salida-appetite-setup.md`. El reporte completo está en `apetito/2026-10/reporte-limit-check.md`, dentro de `estado-riesgos/96845678-0-aseguradora-de-los-andes-sintetica/`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.