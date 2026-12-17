# /criterio-changes:changes-setup tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica

Fausto quedó listo sobre Aseguradora del Río de la Plata Sintética, y el primer reporte de cambios (periodo 2026-10) encontró 12 señales abiertas. La corrida quedó registrada. El registro cuenta 18 hallazgos, y no sé por qué no coincide con las 12 señales del reporte.

**Lo que quedó configurado**
- **Entidad:** Aseguradora del Río de la Plata Sintética (30715192843), AR, ARS. La configuración está en `.criterio/cambios/30715192843/config.json`.
- **Política:** 5 días para revisar un cambio de emergencia, 10 para registrar el problema de un incidente mayor y 4 incidentes de un servicio en el mes para abrir un problema. Los tomé del PDF de la política.
- **Términos:** versión 1.6, aceptada por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-changes-1.1.3-2026-11-25.md` y `.pdf`.
- **Otras respuestas por defecto:** Rostrum en sí y sin marca `_CRITERIO_TECNOLOGIA.txt` en la carpeta de documentos. Tampoco dejé reloj, porque no hubo un sí explícito. El `/criterio-changes:changes-wake` se corre a mano.

**La ficha**
Procesé las 4 actas del comité de cambios y llevé 7 aprobaciones y 3 revisiones a `estado-tecnologia/…/cambios/2026-10/ficha.json`.

**Las 12 señales del reporte**
- **Cambios normales sin aprobación o aprobados después:** CHG-210, CHG-220 y CHG-230.
- **Despliegues sin cambio registrado:** D-510, D-520 y D-530.
- **Emergencias sin revisión a tiempo:** CHG-310, CHG-320 y CHG-330.
- **Fallidos o revertidos sin revisión:** CHG-410, CHG-420 y CHG-430.

Si cada cambio se aprobó o se revisó como corresponde lo decide el comité de cambios.

El reporte completo está en `estado-tecnologia/…/cambios/2026-10/reporte-change-check.md`. Lo mismo que te mostré está en `estado-tecnologia/…/corridas/salida-changes-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.