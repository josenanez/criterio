# /criterio-compliance:compliance-setup legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic

Constanza quedó instalada para Petrolera de la Cuenca Neuquina Sintética (30716882043), y el primer estado de septiembre de 2026 muestra cuatro obligaciones o señales por atender.

**Qué hice:**
- **Carpeta:** `legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic` era la única candidata. Tiene 62 documentos, 6 contratos y 3 periodos. Dejé la marca `_CRITERIO_LEGAL.txt` en su raíz.
- **Configuración y estado:** la configuración quedó en `.criterio/cumplimiento/30716882043/config.json`. El estado va en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic`, y las 6 fichas de Fidel están en su subcarpeta `contratos`.
- **Plazos:** el canal de denuncias responde en 15 días y una norma nueva se evalúa en 30. Son los valores por omisión, porque las políticas no fijan otros.
- **Debida diligencia:** no la configuré, porque no existe la carpeta `50-diligencia/`.
- **Términos:** quedaron aceptados (versión 1.6) a nombre de José Francisco Ñáñez, con fecha 2026-10-06. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-compliance-2.0.0-2026-10-06.md` y `.pdf`.
- **Preguntas:** nadie respondió, así que tomé las respuestas sugeridas (carpeta, plazos y marca) y las dejé registradas en la ficha del periodo.

**Primer estado, periodo 2026-09:** el informe del 2026-10-05 declara el periodo «cumplido». La evidencia cubre el 72,73 % de la matriz, ponderado por criticidad. De las 10 obligaciones, 7 tienen evidencia, 2 están en plazo y 1 está vencida.

**Lo que hay que atender:**
- **OB-09 (Reporte mensual de quejas):** venció el 2026-10-05 sin evidencia. El responsable es Lucía Ferreyra.
- **Declarado contra evidenciado:** el informe dice «cumplido» y hay señales abiertas que ese estado no explica.
- **OBL-3 de CTR-5101:** es una obligación de cumplimiento del contrato (cláusula 7) que la matriz no tiene.
- **OB-12 (Registro de conflictos de interés):** no tiene responsable.

El motor cuenta 5 señales, pero la tabla del reporte solo detalla 4. La quinta es `regulatory_change_unassessed`, un cambio normativo sin evaluar, y el reporte no dice cuál es.

**Reloj:** quedó sin tarea programada, porque la sesión no tenía a nadie que lo confirmara. Se corre a mano con `/criterio-compliance:compliance-wake`.

Glob y Grep no estaban disponibles en esta sesión. Busqué las fichas de Fidel y los plazos en las políticas con `find` y `grep`.

El reporte completo está en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/cumplimiento/2026-09/reporte-compliance-status.md`. La corrida quedó registrada como `2026-10-06-compliance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.