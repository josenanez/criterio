# /criterio-changes:incident-check 

Términos vigentes (versión 1.6), aceptados por José Francisco Ñáñez. Dos incidentes mayores de octubre siguen sin causa dentro del plazo de la política. La decisión es del área de tecnología.

# Cada incidente mayor con su causa · Servicios Profesionales del Canal Sintético · periodo 2026-11

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `incident-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Un incidente mayor no tiene un registro de problema con su causa en el plazo de la política (`major_incident_without_problem`) | INC-610 · S-02: incidente mayor resuelto el 2026-10-04. No tiene registro de problema y la política da 10 días. | 42 | `20-servicio/incidentes_2026-10.xlsx` fila 5 |
| 2 | Un incidente mayor no tiene un registro de problema con su causa en el plazo de la política (`major_incident_without_problem`) | INC-620 · S-01: incidente mayor resuelto el 2026-10-12. Su problema, PRB-620, no tiene causa y la política da 10 días. | 34 | `20-servicio/incidentes_2026-10.xlsx` fila 6 · `20-servicio/problemas.xlsx` fila 3 |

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

La corrida quedó registrada como `2026-11-25-incident-check-1`. Lo mostrado está guardado en `estado-tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sintticos/corridas/salida-incident-check.md`.

El reporte lo generó el motor, pero no encontré el archivo `reporte-incident-check.md` en la carpeta del periodo. Copié el texto a la salida de la corrida desde lo que imprimió el motor.

El motor no pidió aceptar los términos, porque ya estaban vigentes. Por eso no registré la aceptación de nuevo.

INC-101, resuelto el 2026-11-20, también aparece sin problema, pero el reporte no lo marca porque aún está dentro del plazo de 10 días.