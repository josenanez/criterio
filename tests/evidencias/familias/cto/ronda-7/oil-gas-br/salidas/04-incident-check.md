# /criterio-changes:incident-check 

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva. Corrí el reporte con fecha de corte 2026-11-25. Dos incidentes mayores no tienen su causa.

# Cada incidente mayor con su causa · Petroleira do Espírito Santo Sintética · periodo 2026-11

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Incidente mayor sin registro de problema con su causa en el plazo (`major_incident_without_problem`) | INC-610 · S-02: resuelto el 2026-10-04. No tiene registro de problema y la política da 10 días. | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | Incidente mayor sin registro de problema con su causa en el plazo (`major_incident_without_problem`) | INC-620 · S-01: resuelto el 2026-10-12. Su problema, PRB-620, no tiene causa y la política da 10 días. | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

La política da 10 días para registrar el problema de un incidente mayor.

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

INC-101 se resolvió el 2026-11-20 y no tiene problema, pero el motor no lo marca como señal. El reporte no dice por qué, y no lo calculo yo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-servicio/incidentes_2026-10.xlsx`
- `20-servicio/problemas.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

**Lo que quedó escrito:** el reporte está en `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica/cambios/2026-11/reporte-incident-check.md`. La salida que te mostré quedó en `…/corridas/salida-incident-check.md`. La corrida quedó registrada como `2026-11-25-incident-check-1`.

Este reporte solo dice qué incidente no tiene su causa. Si un incidente es mayor y cómo se trata lo decide el área de tecnología.