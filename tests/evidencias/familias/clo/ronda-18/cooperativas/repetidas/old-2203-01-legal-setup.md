# /criterio-legal:legal-setup legal/1790012345001-cooperativa-sierra-alta

Fidel quedó instalado sobre Cooperativa Sierra Alta (RUC 1790012345001). Se procesaron los 7 contratos y quedaron 5 señales por revisar.

- **Entidad y carpeta:** había una sola carpeta candidata, `legal/1790012345001-cooperativa-sierra-alta`. La entidad es una cooperativa de Ecuador con moneda USD, y la dejé como no pública. Los umbrales son los del ejemplo: 60 días para vencimientos, 30 para preavisos y 30 para la antigüedad del certificado. La lista de feriados quedó vacía, porque el 2026-10-12 del ejemplo es feriado de Colombia.
- **Configuración y estado:** la configuración está en `.criterio/legal/1790012345001/config.json`. El estado se guarda fuera de los documentos, en `estado-legal/1790012345001-cooperativa-sierra-alta`.
- **Términos:** quedó registrada la aceptación de la versión 1.6 por José Francisco Ñáñez, con fecha 2026-10-06. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca:** dejé `_CRITERIO_LEGAL.txt` en la carpeta de documentos. Es lo único que escribí allí.
- **Fichas:**
  - Convertí 34 documentos, ninguno ilegible, y armé 7 fichas, una por contrato, sin `record_issues`.
  - El calendario muestra el reporte de operaciones de CTR-201, vencido hace 6 días (OBL-3) y con evidencia entregada. Muestra también la terminación de CTR-205 y su informe final, ambos en 45 días. En CTR-205, el acta del 2026-09-18 decidió renovar.
- **Señales:**
  - El cálculo dejó pagos por encima del valor (1).
  - Un contrato vencido sigue activo (1).
  - Hay una reforma sin inscribir (1).
  - El registro no cuadra con los documentos (1).
  - Un certificado de contraparte está vencido (1).
  - Esos cinco hallazgos se detallan en otros comandos, como `authority-check`, `contract-execution` y `contract-register`, que no corrí.
- **Preguntas:** nadie respondió, así que tomé siete respuestas de los documentos y la configuración de ejemplo. No inventé nada.
- **Reloj:** no creé la tarea diaria, porque no hubo un sí explícito. Queda sin reloj, y se corre a mano con `/criterio-legal:legal-wake`.
- **Corrida:** el reporte tal como lo mostré está en `estado-legal/1790012345001-cooperativa-sierra-alta/corridas/salida-legal-setup.md`. La corrida quedó registrada con 5 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.