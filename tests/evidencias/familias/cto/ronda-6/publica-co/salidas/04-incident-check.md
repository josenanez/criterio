# /criterio-changes:incident-check 

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar la aceptación. Hay dos incidentes mayores sin causa dentro del plazo de la política; la decisión sobre ellos es del área de tecnología.

# Cada incidente mayor con su causa · Agencia Distrital de Trámites Sintética · periodo 2026-11

**Entidad:** Agencia Distrital de Trámites Sintética (899999561) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `major_incident_without_problem` | INC-610 · S-02: incidente mayor resuelto el 2026-10-04. No tiene un registro de problema, y la política da 10 días. | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | `major_incident_without_problem` | INC-620 · S-01: incidente mayor resuelto el 2026-10-12. Su problema, PRB-620, no tiene causa, y la política da 10 días. | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

**Días de la política para registrar el problema de un incidente mayor:** 10.

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

**Lo que no se pudo procesar:** nada, todo se procesó.
**Preguntas que hizo:** ninguna.

**Fuentes:** `20-servicio/incidentes_2026-10.xlsx`, `20-servicio/problemas.xlsx`, F-01 (families/criterio-cto/FUENTES.es.md).

La salida quedó en `estado-tecnologia/899999561-agencia-distrital-de-tramites-sintetica/corridas/salida-incident-check.md`. La corrida quedó registrada como `2026-11-25-incident-check-1`.