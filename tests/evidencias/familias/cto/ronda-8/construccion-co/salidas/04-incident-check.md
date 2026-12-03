# /criterio-changes:incident-check 

Los términos (v1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar la aceptación de nuevo. Corrí el reporte con `--today 2026-11-25`. Hay dos incidentes mayores del periodo 2026-11 que siguen sin su causa.

# Cada incidente mayor con su causa · Constructora del Valle de Aburrá Sintética · periodo 2026-11

**Entidad:** Constructora del Valle de Aburrá Sintética (901888345) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.8.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `major_incident_without_problem` | INC-610 · S-02: resuelto el 2026-10-04. No tiene registro de problema y la política da 10 días. | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | `major_incident_without_problem` | INC-620 · S-01: resuelto el 2026-10-12. Su problema, PRB-620, no tiene causa y la política da 10 días. | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

Días de la política para registrar el problema de un incidente mayor: 10.

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

Todo lo que llegó se procesó. El agente no hizo preguntas en esta corrida.

**Fuentes:** `20-servicio/incidentes_2026-10.xlsx`, `20-servicio/problemas.xlsx` y F-01.

La corrida quedó registrada con el id `2026-11-25-incident-check-1`. El texto mostrado está en `estado-tecnologia/901888345-constructora-del-valle-de-aburra-sintetica/corridas/salida-incident-check.md`. Calificar los incidentes y decidir qué hacer con ellos le corresponde al área de tecnología.