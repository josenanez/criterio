# /criterio-compliance:compliance-setup legal/900123456-banco-andino

Constanza quedó instalada sobre Banco Andino (900123456), y el primer estado de septiembre de 2026 ya está calculado. No quedó ni la marca `_CRITERIO_LEGAL.txt` ni el reloj, porque nadie los autorizó en esta sesión sin interfaz.

**Qué quedó hecho**
- **Configuración:** `.criterio/cumplimiento/900123456/config.json`. Los plazos de debida diligencia los tomé del manual: actualización cada 12, 24 y 36 meses según el riesgo sea alto, medio o bajo, consulta en listas cada 90 días y alertas gestionadas en 30 días.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-10-06. El comprobante está en `.criterio/terminos/aceptacion-criterio-compliance-2.0.0-2026-10-06.md` y en `.pdf`.
- **Ficha:** `estado-legal/900123456-banco-andino/cumplimiento/2026-09/ficha.json` registra el estado que declara el informe de septiembre: cumplido, con fecha 2026-10-05.
- **Reporte:** `estado-legal/900123456-banco-andino/cumplimiento/2026-09/reporte-compliance-status.md`. El motor lo escribe con el avance ponderado por criticidad (72,73 % con evidencia), y los números de abajo salen de él.
- **Corrida:** registrada como `2026-10-06-compliance-setup-1`, con la salida en `corridas/salida-compliance-setup.md`.

**Lo que muestra el reporte**
- **Declarado contra evidenciado:** el informe declara el periodo cumplido, pero el reporte dice que hay 4 señales abiertas que ese estado no explica.
- **OB-09 (reporte mensual de quejas):** venció el 2026-10-05 y no tiene evidencia. El responsable es Diana Cruz.
- **OB-12 (registro de conflictos de interés):** no tiene responsable en la matriz.
- **CTR-101, OBL-3 (reporte de operaciones al oficial de cumplimiento):** es una obligación de cumplimiento del contrato que la matriz no tiene.
- **Otras señales:** el cálculo da 7 señales en total. Las tres que no salen en este reporte son una persona expuesta políticamente sin aprobación, una actualización de conocimiento del tercero vencida y una norma sin evaluar. Las muestran la debida diligencia y la vigilancia normativa.

**Lo que decidí sin que nadie contestara**
- **Marca:** no dejé `_CRITERIO_LEGAL.txt` en la carpeta. Es lo único que se escribe dentro de los documentos y no había un sí. La pregunta quedó en la ficha sin respuesta, y el reporte la muestra como `None`.
- **Reloj:** no creé la tarea programada, por la misma razón. Se corre a mano con `/criterio-compliance:compliance-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.