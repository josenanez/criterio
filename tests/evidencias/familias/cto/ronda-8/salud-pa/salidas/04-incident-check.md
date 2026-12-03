# /criterio-changes:incident-check 

De los cuatro incidentes mayores del periodo, dos no tienen todavía el registro de problema con su causa dentro del plazo de la política. Los términos estaban vigentes, así que corrí el reporte.

# Cada incidente mayor con su causa · Clínica Bahía de Panamá Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.8.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `major_incident_without_problem` | INC-610 · S-02: resuelto el 2026-10-04, no tiene registro de problema. La política da 10 días. | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | `major_incident_without_problem` | INC-620 · S-01: resuelto el 2026-10-12. Su problema, PRB-620, no tiene causa. La política da 10 días. | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

Plazo de la política para registrar el problema de un incidente mayor: 10 días.

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

**No se pudo procesar:** nada, todo lo que llegó se procesó.
**Preguntas que hizo:** ninguna en esta corrida.
**Fuentes:** `20-servicio/incidentes_2026-10.xlsx`, `20-servicio/problemas.xlsx`, F-01 (families/criterio-cto/FUENTES.es.md).

El reporte completo quedó en `estado-tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica/cambios/2026-11/reporte-incident-check.md`. Lo que te mostré quedó guardado en `corridas/salida-incident-check.md`, y la corrida quedó registrada como `2026-11-25-incident-check-1`.