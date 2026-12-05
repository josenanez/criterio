# /criterio-legal:legal-setup legal/900123456-banco-andino

Fidel quedó instalado sobre Banco Andino (NIT 900123456). Procesé los 6 contratos y el calendario encontró 2 cosas que atender. Nadie pudo contestar preguntas en esta prueba, así que tomé la respuesta que salía de los documentos en cada una.

**Lo que quedó fijado**
- **Entidad:** Banco Andino, Colombia, COP. No es entidad pública.
- **Umbrales:** los del ejemplo (60 días de aviso de vencimiento, 30 de preaviso, 30 de antigüedad del certificado).
- **Estado:** `estado-legal/900123456-banco-andino`, fuera de la carpeta de documentos.
- **Términos 1.6:** los registré a nombre de José Francisco Ñáñez, con fecha 2026-10-06. El comprobante está en `.criterio/terminos/aceptacion-criterio-legal-2.0.0-2026-10-06.md` y `.pdf`.
- **Marca de la carpeta:** no dejé `_CRITERIO_LEGAL.txt`, porque nadie podía autorizarlo.
- **Reloj:** no programé ninguna tarea. Queda `/criterio-legal:legal-wake` para correrlo a mano.

**Qué hay que atender (calendario al 2026-10-06)**
1. **CTR-104, Licencias del Norte:** el informe mensual de agosto venció el 2026-09-05 y no hay evidencia en `40-ejecucion/`. Van 31 días.
2. **CTR-104, preaviso:** el límite para avisar la no renovación es el 2026-11-01, dentro de 26 días, y nadie ha decidido. La decisión es de una persona.

El resto del calendario es lo que viene: CTR-105 termina el 2026-11-20 y CTR-103 y CTR-104 el 2026-12-31. En CTR-105 el comité decidió renovar el 2026-09-18.

**Otras señales.** El cruce con la matriz y el registro dio 7 señales en total. Entre ellas hay 1 firma sin facultad, 1 garantía faltante y 1 diferencia entre el registro y el contrato. No las detallé porque no son parte del calendario. El detalle sale con `/criterio-legal:authority-check`, `/criterio-legal:contract-execution` y `/criterio-legal:contract-register`.

**Qué no sabe el motor.** Las pólizas no traen valor asegurado ni fecha de entrega, y los documentos no los dicen. Los dejé vacíos en las fichas.

El reporte completo está en `estado-legal/900123456-banco-andino/contratos/reporte-obligations-calendar.md`. Lo que te mostré lo registré en `estado-legal/900123456-banco-andino/corridas/salida-legal-setup.md`, como la corrida `2026-10-06-legal-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.