# /criterio-sales:sales-setup comercial/MBA120315KT4-manufacturas-del-bajio

Augusto quedó instalado sobre Manufacturas del Bajío (MBA120315KT4), con la ficha de octubre armada y el primer reporte generado. Nadie contestó preguntas, así que tomé las respuestas sugeridas por los documentos.

**Lo que decidí por mi cuenta (cámbialo si no te sirve)**
- **Periodo:** 2026-10, porque es el del acta del comité y el de la liquidación. El corte de las exportaciones es el 2026-11-03.
- **Fechas del CRM:** mes/día. Las tres exportaciones de `10-crm/` son de Salesforce (19 filas cada una, sin columnas faltantes).
- **Umbrales:** los de la política comercial, 30 días sin actividad y hasta 2 corridas del cierre.
- **Marca:** dejé `_CRITERIO_COMERCIAL.txt` en la carpeta de la entidad.
- **Términos:** versión 1.6 aceptada a nombre de José Francisco Ñáñez el 2026-11-05. El comprobante está en `.criterio/terminos/aceptacion-criterio-sales-1.8.0-2026-11-05.md` y `.pdf`.
- **Reloj:** quedó sin tarea programada, porque nadie pudo confirmarla. A mano se corre con `/criterio-sales:sales-wake`.

**La ficha de 2026-10**
- Procesé 17 documentos de evidencia: 13 propuestas y 4 órdenes de compra.
- El pronóstico que el comité comprometió el 2 de octubre es de 4,662,000. El mejor escenario de 7,104,000 no se comprometió y no entra.

**Lo que muestra el reporte `pipeline-check`**
- **Compromiso sin orden de compra (5 oportunidades):** OPP-1403, OPP-1420, OPP-1421, OPP-1422 y OPP-1423. Suman 7,560,000 en el CRM.
- **Detenidas sin actividad (5 oportunidades):** OPP-1405, OPP-1424, OPP-1425, OPP-1426 y OPP-1427. Llevan entre 54 y 61 días en «Calificación».
- **Otras señales:** el motor encontró 13 en total. Las demás (un cliente perdido con oportunidad abierta, la meta contra lo cerrado y un cliente perdido sin motivo) salen en sus propios comandos.

El reporte completo y lo que te mostré están en `estado-comercial/MBA120315KT4-manufacturas-del-bajio/corridas/salida-sales-setup.md`. La corrida quedó registrada con el id `2026-11-05-sales-setup-1`.

La configuración está en `.criterio/comercial/MBA120315KT4/config.json`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.