# /criterio-changes:incident-check 

Dos incidentes mayores de octubre siguen sin causa pasado el plazo de la política. INC-610 no tiene registro de problema. INC-620 tiene PRB-620, pero ese problema no tiene causa. La decisión es del comité de cambios y del área de tecnología.

# Cada incidente mayor con su causa · Telecomunicaciones del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Pacífico Sintéticas (TPS150310AB7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.5.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente mayor no tiene un registro de problema con su causa en el plazo de la política (`major_incident_without_problem`) | INC-610 · S-02: incidente mayor resuelto el 2026-10-04; no tiene un registro de problema, y la política da 10 días | — | — | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | Un incidente mayor no tiene un registro de problema con su causa en el plazo de la política (`major_incident_without_problem`) | INC-620 · S-01: incidente mayor resuelto el 2026-10-12; su problema, PRB-620, no tiene causa, y la política da 10 días | — | — | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

## El resultado

**Días de la política para registrar el problema de un incidente mayor:** 10.

| Incidente mayor | Servicio | Resuelto | Problema | Con causa |
|---|---|---|---|---|
| INC-100 | S-01 | 2026-10-03 | PRB-100 | sí |
| INC-101 | S-02 | 2026-11-20 | — | no |
| INC-610 | S-02 | 2026-10-04 | — | no |
| INC-620 | S-01 | 2026-10-12 | PRB-620 | no |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-servicio/incidentes_2026-10.xlsx`
- `20-servicio/problemas.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-incident-check-1`. El texto mostrado está en `estado-tecnologia/tps150310ab7-telecomunicaciones-del-pacifico-sinteticas/corridas/salida-incident-check.md`.

Los términos ya estaban vigentes en la configuración, con aceptación registrada en la versión 0.5.0. No hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez para esta prueba.