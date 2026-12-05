# /criterio-legal:legal-setup legal/900123456-banco-andino

Fidel quedó instalado sobre Banco Andino (NIT 900123456). Procesó los 6 contratos y el motor encontró 7 señales.

**Cómo respondí las preguntas.** Nadie contestaba en esta sesión, así que tomé las respuestas de los documentos:
- **Entidad:** Banco Andino, Colombia, COP, entidad privada.
- **Carpeta:** `legal/900123456-banco-andino`. Era la única candidata.
- **Matriz de atribuciones:** existe, con 3 firmantes.
- **Umbrales:** los de `config.example.json`, porque nadie los cambió. Son 60 días para vencimientos, 30 para preavisos y 30 de antigüedad máxima del certificado.
- **Estado:** `estado-legal/900123456-banco-andino`, fuera de los documentos.

**Términos.** Registré la aceptación de José Francisco Ñáñez para la versión 1.6, con fecha 2026-10-06. El comprobante en Markdown y PDF está en `.criterio/terminos/aceptacion-criterio-legal-2.0.0-2026-10-06.md` y `.pdf`.

**Fichas.** Convertí 28 documentos y escribí las 6 fichas en `estado-legal/900123456-banco-andino/contratos/`. Validaron sin `record_issues`. Lo que los documentos no dicen quedó vacío, por ejemplo el monto de las pólizas y la fecha en que se entregaron.

**Calendario, con corte al 2026-10-06:**
1. **Obligación vencida sin evidencia:** en CTR-104, el informe mensual de ejecución venció el 2026-09-05 y no hay evidencia en `40-ejecucion/`. Lleva 31 días.
2. **Preaviso cerca:** en CTR-104, el preaviso de no renovación vence el 2026-11-01, en 26 días, y nadie decidió.

Las otras 5 señales que contó el motor las tratan otros comandos. Son una firma sin facultad, un proceso con plazo vencido, un proceso sin provisión, una garantía faltante y una diferencia entre el registro y el contrato. Para verlas están `/criterio-legal:authority-check`, `/criterio-legal:contract-execution`, `/criterio-legal:contract-register` y `/criterio-legal:litigation-watch`.

**Lo que no hice:**
- **Reloj:** no lo creé, porque pide un sí explícito. Queda sin reloj y se corre a mano con `/criterio-legal:legal-wake`.
- **Marca `_CRITERIO_LEGAL.txt`:** no la dejé en la carpeta de documentos, porque nadie la autorizó.

**Dónde quedó todo:**
- **Reporte del calendario:** `estado-legal/900123456-banco-andino/contratos/reporte-obligations-calendar.md`.
- **Salida de esta corrida:** `estado-legal/900123456-banco-andino/corridas/salida-legal-setup.md`. La corrida quedó registrada como `2026-10-06-legal-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.