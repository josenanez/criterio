# /criterio-legal:legal-setup legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic

Fidel quedó instalado sobre Petrolera de la Cuenca Neuquina Sintética (CUIT 30716882043). Procesé 28 documentos, armé las fichas de los 6 contratos y la corrida quedó registrada. Nadie contestó preguntas, así que tomé las respuestas de los documentos.

**Qué quedó hecho**
- **Carpeta:** había una sola candidata y la tomé.
- **Configuración:** entidad en Argentina, moneda ARS, entidad no pública. Los umbrales son los del ejemplo: 60 días para vencimientos, 30 para preavisos y 30 de antigüedad máxima del certificado. Quedó en `.criterio/legal/30716882043/config.json` y el motor la validó sin problemas.
- **Términos:** los mostré y registré la aceptación a nombre de José Francisco Ñáñez, fecha 2026-10-06. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca `_CRITERIO_LEGAL.txt`:** no la dejé en la carpeta de documentos, porque nadie la autorizó.
- **Reloj diario:** no lo programé, porque nadie lo confirmó. Se corre a mano con `/criterio-legal:legal-wake`.

**Qué encontró**
- **CTR-5104:** el informe mensual de agosto venció el 2026-09-05 y no hay evidencia (31 días). El preaviso de no renovación vence el 2026-11-01, en 26 días, y nadie decidió.
- **CTR-5101:** Lucía Ferreyra firmó por 96.000.000 y la matriz de atribuciones no le da facultad para ese tipo y monto.
- **CTR-5103:** el contrato exige garantía de calidad y no hay póliza aportada.
- **CTR-5102:** el registro dice 72.000.000 y el contrato con su otrosí dice 60.000.000.
- **Actas:** el acta JD-2026-09 se aprobó con 40 % de asistencia y los estatutos piden 60 %. La reforma de estatutos del acta AS-2026-02 sigue sin inscribirse tras 62 días.

Lo pagado contra lo pactado no se revisó en este setup. Lo hace `/criterio-legal:contract-execution`.

El calendario completo está en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/contratos/reporte-obligations-calendar.md`. Lo que te mostré, tal cual, quedó en `corridas/salida-legal-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.