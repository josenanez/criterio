# /criterio-legal:board-minutes 

Los términos están vigentes (versión 1.6), así que corrí el reporte de libros societarios de Cooperativa Sierra Alta con fecha de corte 2026-10-06.

**Lo que hay que atender (1 señal):**
- **Reforma sin inscribir:** el acta AS-2026-02 del 2026-08-05 aprobó la «Reforma de estatutos: cambio del objeto social». Esa decisión se inscribe y no consta inscrita después de 62 días. El motor da 32 días. Fuente: `70-societario/actas.csv`, fila 5.

**Las 4 actas del libro:**

| Acta | Órgano | Fecha | Quórum pedido | Asistencia | Decisión | Se inscribe | Inscrita |
|---|---|---|---|---|---|---|---|
| AS-2026-01 | Asamblea de accionistas | 2026-03-20 | 51.00 | 78.00 | Aprobación de estados financieros | no | — |
| JD-2026-07 | Junta directiva | 2026-07-15 | 60.00 | 80.00 | Nombramiento del representante legal suplente | sí | 2026-07-29 |
| JD-2026-09 | Junta directiva | 2026-09-10 | 60.00 | 100.00 | Aprobación del presupuesto de tecnología | no | — |
| AS-2026-02 | Asamblea de accionistas | 2026-08-05 | 70.00 | 85.00 | Reforma de estatutos: cambio del objeto social | sí | — |

En ninguna acta la asistencia queda por debajo del quórum pedido. No evalúo la validez de ninguna decisión; eso lo decide la persona.

Todo lo que llegó se procesó, y el reporte no hizo preguntas.

**Registro de la corrida:** guardé lo mostrado en `<espacio>/.criterio/legal/1790012345001/corridas/salida-board-minutes.md`. La corrida quedó registrada como `2026-10-06-board-minutes-1`.

Hay una discrepancia que no pude explicar: el motor registró 5 hallazgos y el reporte muestra una sola señal. Conviene revisarla antes de apoyarse en el conteo.

Antes de correr el reporte creé la carpeta `corridas/` dentro de la carpeta de estado de la entidad. No existía.