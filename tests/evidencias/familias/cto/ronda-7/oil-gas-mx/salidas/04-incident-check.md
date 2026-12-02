# /criterio-changes:incident-check 

Los términos estaban vigentes (versión 1.6, aceptación registrada), así que no hizo falta pedir nada más.

Hay dos incidentes mayores sin su causa en el plazo de 10 días de la política. Todo lo que llegó se procesó.

# Cada incidente mayor con su causa · Operadora de Campos del Tabasco Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Incidente mayor sin registro de problema con su causa en el plazo (`major_incident_without_problem`) | INC-610 · S-02: resuelto el 2026-10-04; no tiene registro de problema | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | Incidente mayor sin registro de problema con su causa en el plazo (`major_incident_without_problem`) | INC-620 · S-01: resuelto el 2026-10-12; su problema, PRB-620, no tiene causa | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

INC-101 tampoco tiene problema ni causa. No aparece entre las señales, porque el reporte no la marca. Los 10 días de la política desde su resolución, el 2026-11-20, no se habían cumplido a la fecha de corte.

**Preguntas que hizo:** ninguna.

**Fuentes:** `20-servicio/incidentes_2026-10.xlsx`, `20-servicio/problemas.xlsx`.

El reporte del motor está en `estado-tecnologia/oct160421ab5-operadora-de-campos-del-tabasco-sintetica/cambios/2026-11/reporte-incident-check.md`. La salida quedó en `corridas/salida-incident-check.md`, y la corrida se registró como `2026-11-25-incident-check-1`. Si el comité de cambios o el área de tecnología deciden cómo se califican estos incidentes, es decisión suya.