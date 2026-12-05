# /criterio-changes:changes-setup tecnologia/155612345-2-2019-banco-del-istmo-sintetico

Fausto quedó instalado sobre Banco del Istmo Sintético (155612345-2-2019, PA, USD), periodo 2026-10, y el primer reporte de cambios está hecho.

**Qué dejé hecho**
- **Configuración:** está en `.criterio/cambios/155612345-2-2019/config.json`. Los plazos salen de la política: 5 días para revisar un cambio de emergencia y 10 para registrar el problema de un incidente mayor. Lo que encuentro se publica en Rostrum.
- **Términos:** José Francisco Ñáñez aceptó la versión 1.6 con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-changes-0.9.0-2026-11-25.md` y `.pdf`.
- **Ficha del periodo:** llevé 6 aprobaciones y 3 revisiones de las actas del comité de cambios. El motor no reportó problemas en la ficha.
- **Reporte:** quedó en `estado-tecnologia/155612345-2-2019-banco-del-istmo-sintetico/cambios/2026-10/reporte-change-check.md`.
- **Corrida:** registrada como `2026-11-25-changes-setup-1`.

**Lo que encontró el reporte `change-check` (8 señales)**

| Señal | Casos |
|---|---|
| Cambio normal sin aprobación, o aprobado después de implementarse | CHG-220 (aprobado 6 días después) y CHG-210 (sin aprobación en las actas) |
| Despliegue sin cambio que lo autorice | D-510 y D-520 (esta cita CHG-999, que no está en la exportación) |
| Emergencia sin revisión en plazo | CHG-310 (sin revisión) y CHG-320 (revisado tarde, 2026-10-22) |
| Fallido o revertido sin revisión | CHG-410 y CHG-420 |

El motor cuenta 12 señales en total. Las otras 4 son dos incidentes mayores sin problema y dos servicios por debajo de su nivel. Esas las muestran `incident-check` y `service-check`, que no corrí en este setup.

**Lo que no hice**
- No dejé la marca `_CRITERIO_TECNOLOGIA.txt` en la carpeta, porque nadie la autorizó.
- No programé el reloj diario, porque exige un sí explícito. Se corre a mano con `/criterio-changes:changes-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.