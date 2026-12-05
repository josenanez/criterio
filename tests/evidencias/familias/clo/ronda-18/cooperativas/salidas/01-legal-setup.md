# /criterio-legal:legal-setup legal/1790012345001-cooperativa-sierra-alta

Fidel quedó listo sobre Cooperativa Sierra Alta (RUC 1790012345001, Ecuador, USD). Procesé los 7 contratos y los 34 documentos, y dejé una ficha por contrato sin `record_issues`.

- **Calendario:** hay tres filas.
  - CTR-201, OBL-3: el reporte de operaciones al oficial de cumplimiento vencía el 2026-09-30 y está entregado.
  - CTR-205: la terminación y el informe final con el acta de liquidación vencen el 2026-11-20, a 45 días. El comité decidió renovar este contrato en el acta del 2026-09-18.
  - Nada más cae entre 30 días atrás y 90 adelante.
- **Cinco señales** salieron del cálculo:
  - pagos sobre el valor
  - contrato vencido que sigue activo
  - reforma sin inscribir
  - registro que no cuadra
  - certificado de la contraparte desactualizado

  Este comando no las detalla. Se ven con `contract-execution`, `authority-check`, `board-minutes` y `contract-register`.
- **Términos:** versión 1.6, aceptada por José Francisco Ñáñez el 2026-10-06. Los comprobantes en Markdown y PDF quedaron en `.criterio/terminos/`.
- **Respuestas que tomé yo, sin que nadie contestara:**
  - Estado en `estado-legal/1790012345001-cooperativa-sierra-alta`.
  - Avisos de 60 días para vencimientos y 30 para preavisos.
  - Certificado de la contraparte con 30 días de antigüedad máxima.
  - Entidad no pública.
  - No dejé la marca `_CRITERIO_LEGAL.txt`, porque nadie autorizó escribir en los documentos.
  - No programé el reloj diario: pide un sí explícito. A mano: `/criterio-legal:legal-wake`.
- **Pendientes:**
  - Feriados: la lista está vacía y no inventé los de Ecuador. Alguien debe agregarlos.
  - Pólizas: no traen monto asegurado ni fecha de entrega, y quedaron vacíos en las fichas.

La salida completa quedó en `estado-legal/1790012345001-cooperativa-sierra-alta/corridas/salida-legal-setup.md`, y la corrida registrada como `2026-10-06-legal-setup-1`. La configuración está en `.criterio/legal/1790012345001/config.json`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.