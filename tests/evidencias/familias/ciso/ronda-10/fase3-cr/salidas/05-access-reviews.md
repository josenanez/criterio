# /criterio-security:access-reviews 

Los términos están vigentes (versión 1.6). El motor ya los tenía aceptados, así que no registré ninguna aceptación nueva. Corté la corrida al 2026-10-15.

# Las revisiones de acceso · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Agente:** Alexis 2.1.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Una revisión decidió revocar o cambiar una cuenta y no hay fecha de ejecución (`access_change_not_executed`) | SYS-COS-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y la cuenta sigue «Activa» | — | 25 | `20-accesos/SYS-COS-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | No hay revisión de accesos registrada para un sistema (`access_review_overdue`) | SYS-COS-03: la tabla pide una cada 183 días | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SYS-COS-01 | 92 días | 2026-09-10 | 2026-12-11 | Seguridad TI |
| SYS-COS-02 | 92 días | 2026-09-20 | 2026-12-21 | Seguridad TI |
| SYS-COS-03 | 183 días | — | — | Seguridad TI |

| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |
|---|---|---|---|---|
| SYS-COS-02 | USR-202 | Revocar | 2026-09-20 | Activa |

**Lo que no se pudo procesar:** todo se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `00-referencia/sistemas_2026-09-30.xlsx` y `20-accesos/SYS-COS-02_revision-accesos_2026-09-20.xlsx`.

El reporte queda en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/seguridad/2026-10/reporte-access-reviews.md`. Lo mostrado quedó guardado en `corridas/salida-access-reviews.md`. La corrida quedó registrada como `2026-10-15-access-reviews-1`.