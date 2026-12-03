# /criterio-security:access-reviews 

Los términos de la versión 1.6 ya estaban vigentes y aceptados (instalada 2.1.0), así que no hizo falta registrar la aceptación. Con fecha de corte 2026-10-15, dos sistemas necesitan atención.

# Las revisiones de acceso · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis 2.1.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Una revisión decidió revocar o cambiar una cuenta y no hay fecha de ejecución (`access_change_not_executed`) | SYS-PAR-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar», no hay fecha de ejecución y la cuenta figura «Activa» | — | 25 | `20-accesos/SYS-PAR-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | La revisión de accesos de un sistema pasó su fecha o no hay ninguna (`access_review_overdue`) | SYS-PAR-03: ninguna revisión registrada; la tabla pide una cada 183 días | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SYS-PAR-01 | 92 días | 2026-09-10 | 2026-12-11 | Seguridad TI |
| SYS-PAR-02 | 92 días | 2026-09-20 | 2026-12-21 | Seguridad TI |
| SYS-PAR-03 | 183 días | — | — | Seguridad TI |

| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |
|---|---|---|---|---|
| SYS-PAR-02 | USR-202 | Revocar | 2026-09-20 | Activa |

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `00-referencia/sistemas_2026-09-30.xlsx`, `20-accesos/SYS-PAR-02_revision-accesos_2026-09-20.xlsx`

La salida quedó en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-access-reviews.md`. La corrida quedó registrada como `2026-10-15-access-reviews-1`.