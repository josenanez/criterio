# /criterio-security:access-reviews 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. Corrí el reporte con corte al 2026-10-15. Dos puntos necesitan atención, uno por sistema.

# Las revisiones de acceso · Banco de Honduras (sintetizado) · periodo 2026-10

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `access-reviews`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una revisión de accesos decidió revocar o cambiar una cuenta y no hay fecha en que se ejecutó (`access_change_not_executed`) | SYS-HON-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y no hay fecha de ejecución; la cuenta figura «Activa» | — | — | 25 | `20-accesos/SYS-HON-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | SYS-HON-03: ninguna revisión de accesos registrada; la tabla pide una cada 183 días | — | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |

## El resultado

| Sistema | Cada | Última revisión | Tocaba | Responsable |
|---|---|---|---|---|
| SYS-HON-01 | 92 días | 2026-09-10 | 2026-12-11 | Seguridad TI |
| SYS-HON-02 | 92 días | 2026-09-20 | 2026-12-21 | Seguridad TI |
| SYS-HON-03 | 183 días | — | — | Seguridad TI |

| Sistema | Cuenta | Decisión | Revisión | Estado de la cuenta |
|---|---|---|---|---|
| SYS-HON-02 | USR-202 | Revocar | 2026-09-20 | Activa |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/sistemas_2026-09-30.xlsx`
- `20-accesos/SYS-HON-02_revision-accesos_2026-09-20.xlsx`

---
La salida quedó en `corridas/salida-access-reviews.md` y la corrida está registrada como `2026-10-15-access-reviews-1`. No hubo preguntas, así que no tomé ninguna respuesta sugerida.