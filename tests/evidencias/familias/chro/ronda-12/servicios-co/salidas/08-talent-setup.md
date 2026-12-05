# /criterio-talent:talent-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Cándido quedó instalado sobre Consultores Asociados del Café Sintéticos (901777654), pero la ficha de las hojas de vida no se llenó. Eso lo hace `/criterio-talent:talent-scan`.

**Respuestas tomadas de los documentos** (nadie las confirmó, porque la sesión no tenía interfaz):
- **Carpeta:** la única candidata, `talento/901777654-consultores-asociados-del-cafe-sinteticos`, con 60 documentos. Quedó marcada con `_CRITERIO_TALENTO.txt`.
- **Plazos y mínimos:** 45 días para cubrir una vacante y 180 días de conservación de datos, según la política de selección. Mínimo 2 canales y respuesta en 15 días, según el procedimiento de selección.
- **Periodo y estándar:** 2026-11 y la CUOC sintética de `00-referencia/estandar/`.
- **Rostrum:** no se publican los reportes.
- **Columnas:** reconocí las de la exportación del ATS y las del registro de autorizaciones. No abrí las del registro de vacantes, que lee el motor; `columns` quedó vacío.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, fecha 2026-11-16. El comprobante, en Markdown y PDF, está en `.criterio/terminos/aceptacion-criterio-talent-1.7.0-2026-11-16.*`.
- **Configuración:** `.criterio/seleccion/901777654/config.json`.

**Primera ficha:**
- **Documentos convertidos:** 37 de los 39 de `30-candidatos/`. Las 2 `foto.jpg` (CAN-A02 y CAN-A06) no se procesan y no se usan.
- **Pendiente:** ninguna hoja de vida ni soporte pasó todavía a la ficha del periodo, así que `compute` los lista como no registrados.
- **Señales del motor:**
  - 2 vacantes pasadas de plazo.
  - 1 candidato sin respuesta.

El reporte `vacancy-status` es el que sigue (`estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/seleccion/2026-11/reporte-vacancy-status.md`):

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-A1 | PV-01 | 2026-08-01 | 45 días | 2026-09-15 | — | 107 | Daniela Cárdenas |
| VAC-A2 | PV-04 | 2026-10-25 | 45 días | 2026-12-09 | — | 22 | Daniela Cárdenas |
| VAC-A3 | PV-03 | 2026-02-01 | 45 días | 2026-03-18 | 2026-03-10 | 37 | Felipe Arango |
| VAC-A4 | PV-07 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | Felipe Arango |

VAC-A1 y VAC-A4 siguen abiertas después de su tope (VAC-A4 con un plazo de 90 días fijado en el registro de vacantes). VAC-A2 está dentro del plazo y VAC-A3 se cerró a tiempo.

**Reloj:** sin reloj, porque no hubo a quién preguntarle. A mano se corre con `/criterio-talent:talent-wake`.

**Corrida registrada:** `2026-11-16-talent-setup-1`. Lo que te mostré quedó en `corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.