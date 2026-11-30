# /criterio-risk-events:event-check 

Los términos (v1.6) ya estaban aceptados desde la versión 1.3.0, así que no hizo falta registrar una aceptación nueva. El reporte del periodo 2026-11 sale con fecha de corte 2026-11-25.

# Cada evento con su registro · Energía del Maule Sintética · periodo 2026-11

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Agente:** Casandra, versión 1.3.0 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Registrado después del plazo (`loss_event_registered_late`) | EV-05 · Caída del sistema SCADA: se descubrió el 2026-07-01 y se registró el 2026-08-20; la política da 30 días | 31.000.000,00 | 20 | `30-eventos/base_de_eventos.xlsx` fila 6 |
| 2 | Registrado después del plazo (`loss_event_registered_late`) | EV-22 · Robo de cable en la red: se descubrió el 2026-06-10 y se registró el 2026-07-25; la política da 30 días | 7.400.000,00 | 15 | `30-eventos/base_de_eventos.xlsx` fila 11 |
| 3 | Evento incompleto (`loss_event_incomplete`) | EV-03 · Error de facturación: la base no trae causa | 4.300.000,00 | — | `30-eventos/base_de_eventos.xlsx` fila 4 |
| 4 | Evento incompleto (`loss_event_incomplete`) | EV-12 · Transformador averiado sin reporte: la base no trae monto | — | — | `30-eventos/base_de_eventos.xlsx` fila 10 |

Del resto de los 13 eventos de la base, solo EV-05 y EV-22 se registraron tarde. Solo EV-03 y EV-12 están incompletos. El reporte completo, con la tabla evento por evento, está en `eventos/2026-11/reporte-event-check.md`.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Preguntas que hizo:** ninguna.
**Fuentes:** `30-eventos/base_de_eventos.xlsx` · F-01 (families/criterio-cro/FUENTES.es.md)

La salida quedó guardada en `corridas/salida-event-check.md`. La corrida quedó registrada como `2026-11-25-event-check-1`, con 12 hallazgos.