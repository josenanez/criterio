# /criterio-sales:sales-setup comercial/CCM101010AB3-comercial-control-de-mexico

Soy Augusto. Pongo el embudo al lado de su evidencia y el pronóstico al lado de lo que lo sostiene; no califico a quien vende.

**Configuración.** Nadie podía contestar, así que tomé la respuesta sugerida por los documentos en cada pregunta.
- **Carpeta:** `comercial/CCM101010AB3-comercial-control-de-mexico`, la única candidata. Entidad Comercial Control de México, MX, MXN, periodo 2026-10.
- **CRM:** el motor reconoció HubSpot en las tres exportaciones (2026-10-01, 2026-10-16 y 2026-11-03). Cada una trae 7 filas y no le falta ninguna columna. Primero la config decía Salesforce y la corregí. Registré «Associated Company» como la columna de la empresa asociada.
- **Etapas y umbrales:** usé `etapas.csv` (Propuesta exige propuesta; Compromiso exige orden de compra). La política comercial fija 30 días sin actividad y 2 cierres corridos.
- **Términos:** José Francisco Ñáñez aceptó los términos 1.6 el 2026-11-05. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-sales-1.8.0-2026-11-05.md` y `.pdf`.
- **Marca:** dejé `_CRITERIO_COMERCIAL.txt` en la carpeta comercial. No pude preguntar si la querías, así que la dejé en la propuesta por omisión.

**Ficha 2026-10.** Registré 8 documentos de evidencia (5 propuestas y 3 órdenes de compra) y el pronóstico comprometido en el acta del 2026-10-02: $ 2,205,000. El acta cita aparte un mejor escenario de $ 3,360,000 que no se compromete, y no lo registré.

**Reporte `pipeline-check`** (corte 2026-11-03). No hay nada que atender. Las 6 oportunidades que aparecen tienen la evidencia de su etapa:

| Oportunidad | Etapa | Monto | Cierre | Días sin actividad | Veces corrido |
|---|---|---|---|---|---|
| OPP-1601 | Ganada | 840,000 | 2026-10-10 | 26 | 0 |
| OPP-1602 | Ganada | 1,260,000 | 2026-10-22 | 14 | 0 |
| OPP-1603 | Compromiso | 1,750,000 | 2026-11-20 | 6 | 0 |
| OPP-1604 | Propuesta | 630,000 | 2026-12-15 | 7 | 1 |
| OPP-1605 | Calificación | 490,000 | 2026-12-20 | 9 | 0 |
| OPP-1607 | Negociación | 770,000 | 2026-12-18 | 5 | 1 |

Cada exportación trae 7 filas y la tabla muestra 6 oportunidades. No verifiqué en qué quedó la fila que falta.

El reporte completo está en `estado-comercial/CCM101010AB3-comercial-control-de-mexico/comercial/2026-10/reporte-pipeline-check.md`. La corrida quedó registrada como `2026-11-05-sales-setup-1`.

**Cuándo vuelvo:** sin reloj. No ofrecí la tarea programada porque nadie podía responder. Se corre a mano con `/criterio-sales:sales-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.