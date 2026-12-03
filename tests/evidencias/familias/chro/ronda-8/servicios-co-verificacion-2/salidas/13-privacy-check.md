# /criterio-talent:privacy-check 

Los términos están vigentes (versión 1.6), así que no hizo falta registrar una aceptación nueva. Hay datos pasados de conservación, autorizaciones que faltan o llegaron tarde, y datos que no se deben tratar. La supresión la hace una persona.

**Lo que hay que atender** (periodo 2026-11, corte 2026-11-16):

| # | Candidato | Señal | Detalle |
|---|---|---|---|
| 1 | CAN-A09 | Conservación vencida (`retention_exceeded`) | Su proceso terminó el 2026-04-10. La política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta (40 días de más). |
| 2 | CAN-A04 | Sin autorización (`consent_missing`) | No está en el registro de autorizaciones. |
| 3 | CAN-A07 | Autorización tardía (`consent_missing`) | La autorización es del 2026-09-17 y sus datos llegaron el 2026-09-05. |
| 4 | CAN-A02 | Dato que no se debe tratar (`protected_data_received`) | Llegó una fotografía. Se excluye del análisis. |
| 5 | CAN-A06 | Dato que no se debe tratar (`protected_data_received`) | Llegó una fecha de nacimiento. Se excluye del análisis. |
| 6 | CAN-A06 | Dato que no se debe tratar (`protected_data_received`) | Llegó una fotografía. Se excluye del análisis. |

Los otros siete candidatos, CAN-A01, A03, A05, A08, A10 y A11, tienen autorización del mismo día en que llegaron sus datos y no tienen datos excluidos. Todo lo que llegó se pudo procesar. No hice preguntas.

**Archivos:**
- El reporte del motor está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/seleccion/2026-11/reporte-privacy-check.md`.
- Lo que te mostré está en `corridas/salida-privacy-check.md`, en la misma carpeta de estado.
- La corrida quedó registrada con el id `2026-11-16-privacy-check-1`, con 15 hallazgos.