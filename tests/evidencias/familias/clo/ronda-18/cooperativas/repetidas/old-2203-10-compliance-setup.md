# /criterio-compliance:compliance-setup legal/1790012345001-cooperativa-sierra-alta

Constanza quedó instalada sobre la Cooperativa Sierra Alta (RUC 1790012345001), y la corrida quedó registrada. El motor validó la configuración sin problemas.

Revisé las 10 obligaciones de la matriz contra su evidencia para el periodo 2026-09. El informe del 2026-10-05 (Gabriela Mora) declara el periodo «con observaciones», y el avance con evidencia es 68.18 %, ponderado por criticidad. Dos obligaciones piden atención:

- **OB-10, declaración mensual de origen de fondos (Gabriela Mora):** la matriz la marca cumplida, pero no hay ninguna evidencia que empiece por OB-10.
- **OB-11, monitoreo mensual de listas restrictivas (Esteban Jácome):** la última evidencia es de 2026-07, y el ciclo anterior no tiene.

La corrida registró 4 hallazgos y el reporte muestra 2. Las otras dos señales son un caso del canal de denuncias vencido y una norma aplicable que no está en la matriz. Las revisan `reports-cases` y `regulatory-watch`.

La carpeta `50-diligencia/` no se pudo procesar. La configuración no trae los plazos de la debida diligencia, así que no se comparan.

Para esta prueba tomé las respuestas de los documentos, sin preguntar a nadie:

- **Periodo y umbrales:** usé 2026-09 y los umbrales de la configuración de Fidel.
- **Fichas de Fidel:** `estado-legal/1790012345001-cooperativa-sierra-alta/contratos`.
- **Términos:** los 1.6 quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-10-06. Los comprobantes en Markdown y PDF están en `.criterio/terminos/aceptacion-criterio-compliance-2.0.0-2026-10-06.*`.
- **Marca de la carpeta:** ya tenía `_CRITERIO_LEGAL.txt`, así que no la pedí de nuevo.
- **Reloj:** no creé la tarea programada, porque nadie pudo dar el sí explícito. Se corre a mano con `/criterio-compliance:compliance-wake`.

Archivos principales, con las rutas desde la carpeta de la sesión:
- `.criterio/cumplimiento/1790012345001/config.json`
- `estado-legal/1790012345001-cooperativa-sierra-alta/cumplimiento/2026-09/ficha.json`
- `estado-legal/1790012345001-cooperativa-sierra-alta/cumplimiento/2026-09/reporte-compliance-status.md`
- `estado-legal/1790012345001-cooperativa-sierra-alta/corridas/salida-compliance-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.