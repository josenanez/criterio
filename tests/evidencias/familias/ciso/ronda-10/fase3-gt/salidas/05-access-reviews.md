# /criterio-security:access-reviews 

Los términos ya estaban vigentes (versión 1.6, aceptada con la versión 2.1.0), así que no hubo que registrar ninguna aceptación. Corrí con `--today 2026-10-15`. La corrida quedó registrada como `2026-10-15-access-reviews-1`.

**Las revisiones de acceso · Banco de Guatemala (sintetizado) · periodo 2026-10**

**Lo que hay que atender**

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `access_change_not_executed` | SYS-GUA-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar», no hay fecha de ejecución y la cuenta sigue «Activa». | — | 25 | `20-accesos/SYS-GUA-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | `access_review_overdue` | SYS-GUA-03: no hay ninguna revisión de accesos registrada y la tabla pide una cada 183 días. | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |

**El resultado**

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SYS-GUA-01 | 92 días | 2026-09-10 | 2026-12-11 | Seguridad TI |
| SYS-GUA-02 | 92 días | 2026-09-20 | 2026-12-21 | Seguridad TI |
| SYS-GUA-03 | 183 días | — | — | Seguridad TI |

| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |
|---|---|---|---|---|
| SYS-GUA-02 | USR-202 | Revocar | 2026-09-20 | Activa |

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Las preguntas que hizo:** ninguna en esta corrida.

**Fuentes**
- `00-referencia/sistemas_2026-09-30.xlsx`
- `20-accesos/SYS-GUA-02_revision-accesos_2026-09-20.xlsx`

El reporte lo escribe el motor en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/<AAAA-MM>/reporte-access-reviews.md`. Mostré lo que imprimió, sin cambios. El archivo `corridas/salida-access-reviews.md` quedó con esa misma salida, tal cual.