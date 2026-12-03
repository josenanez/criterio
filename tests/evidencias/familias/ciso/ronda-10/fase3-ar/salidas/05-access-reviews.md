# /criterio-security:access-reviews 

# Las revisiones de acceso · Banco de Argentina (sintetizado) · periodo 2026-10

Los términos estaban vigentes (v1.6), así que no registré ninguna aceptación. Hay dos señales: una cuenta que la revisión mandó revocar y sigue activa, y un sistema que nunca ha tenido revisión de accesos.

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una revisión de accesos decidió revocar o cambiar una cuenta y no hay fecha en que se ejecutó (`access_change_not_executed`) | SYS-ARG-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y no hay fecha de ejecución; la cuenta figura «Activa» | — | — | 25 | `20-accesos/SYS-ARG-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | SYS-ARG-03: ninguna revisión de accesos registrada; la tabla pide una cada 183 días | — | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SYS-ARG-01 | 92 días | 2026-09-10 | 2026-12-11 | Seguridad TI |
| SYS-ARG-02 | 92 días | 2026-09-20 | 2026-12-21 | Seguridad TI |
| SYS-ARG-03 | 183 días | — | — | Seguridad TI |

| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |
|---|---|---|---|---|
| SYS-ARG-02 | USR-202 | Revocar | 2026-09-20 | Activa |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/sistemas_2026-09-30.xlsx`
- `20-accesos/SYS-ARG-02_revision-accesos_2026-09-20.xlsx`

---
La corrida quedó registrada como `2026-10-15-access-reviews-1`. La salida completa está en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/corridas/salida-access-reviews.md`.