# /criterio-legal:obligations-calendar 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.9.1), así que no registré ninguna aceptación nueva. La corrida es del 2026-10-06 y quedó registrada como `2026-10-06-obligations-calendar-1`.

El reporte completo está en `estado-legal/30716882043-petrolera-de-la-cuenca-neuquina-sintetic/contratos/reporte-obligations-calendar.md`. Es el que muestro abajo, tal cual lo escribió el motor.

**Lo que hay que atender:**

| # | Señal | Qué | Responsable | Días |
|---|---|---|---|---|
| 1 | Obligación vencida sin evidencia | CTR-5104 · OBL-1 · Informe mensual de ejecución (agosto): venció el 2026-09-05 y no hay evidencia en `40-ejecucion/` (contrato, cláusula 5) | Licencias de Interpretación Sísmica Sintética S.A. | 31 |
| 2 | Preaviso de no renovación cercano | CTR-5104: el preaviso de no renovación vence el 2026-11-01, en 26 días, y nadie decidió | — | 26 |

**El resultado** (ventana de 30 días atrás a 90 adelante):

| Fecha | Contrato | Qué | Días |
|---|---|---|---|
| 2026-09-30 | CTR-5101 | OBL-3 · Reporte de operaciones al oficial de cumplimiento (con evidencia en `40-ejecucion/`) | -6 |
| 2026-11-01 | CTR-5104 | límite del preaviso | 26 |
| 2026-11-20 | CTR-5105 | terminación | 45 |
| 2026-11-20 | CTR-5105 | OBL-2 · Informe final y acta de liquidación | 45 |
| 2026-12-31 | CTR-5103 | terminación | 86 |
| 2026-12-31 | CTR-5103 | OBL-2 · Informe final y acta de liquidación | 86 |
| 2026-12-31 | CTR-5104 | terminación | 86 |
| 2026-12-31 | CTR-5104 | OBL-2 · Informe final y acta de liquidación | 86 |

La decisión de renovar o terminar es de una persona. Todo lo que llegó se procesó y el motor no hizo preguntas.

Fuente: `contratos/CTR-5104-licencias-de-interpretacion-sismica-sint/10-contrato/contrato.md`.