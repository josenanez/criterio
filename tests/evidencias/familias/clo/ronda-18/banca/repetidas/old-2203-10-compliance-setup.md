# /criterio-compliance:compliance-setup legal/900123456-banco-andino

Constanza quedó instalada sobre Banco Andino (900123456). El primer estado del periodo 2026-09 muestra seis señales abiertas, aunque el informe del periodo declara «cumplido».

**Instalación**
- **Carpeta:** `legal/900123456-banco-andino`, la única candidata. La configuración quedó en `.criterio/cumplimiento/900123456/config.json`.
- **Periodo y fichas:** periodo 2026-09, con las 6 fichas de Fidel en `estado-legal/900123456-banco-andino/contratos`.
- **Plazos:** los de omisión (15 días para responder en el canal de denuncias, 30 para evaluar una norma nueva).
- **Términos:** versión 1.6, registrados a nombre de José Francisco Ñáñez con fecha 2026-10-06. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca `_CRITERIO_LEGAL.txt`:** no la dejé. Nadie autorizó escribir dentro de los documentos y la sesión no tenía a quién preguntar.
- **Reloj:** sin tarea programada, porque nadie la autorizó. Se corre a mano con `/criterio-compliance:compliance-wake`.

**Estado de 2026-09**
- **Avance con evidencia:** 72,73 %, ponderado por criticidad.
- **OB-09 (quejas, Diana Cruz):** venció el 2026-10-05 y no tiene evidencia.
- **Declarado contra evidenciado:** el informe dice «cumplido», pero el motor ve 4 señales abiertas que ese estado no explica.
- **CTR-101 OBL-3:** el contrato, en su cláusula 7, tiene una obligación de cumplimiento que la matriz no incluye.
- **OB-12:** no tiene responsable. No lo completé.
- **Señales sin detalle en el reporte:** el motor cuenta 6 en total, pero el reporte solo detalla 4. Las otras dos son `pep_without_approval` y `regulatory_change_unassessed`. No sé qué terceros ni qué norma las provocan. Están en `estado-legal/900123456-banco-andino/cumplimiento/2026-09/resultados.json`.
- **Diligencia:** no se procesó `50-diligencia/`, porque la configuración no trae sus plazos.

El reporte completo está en `estado-legal/900123456-banco-andino/cumplimiento/2026-09/reporte-compliance-status.md`. La corrida quedó registrada como `2026-10-06-compliance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.