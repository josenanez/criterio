# /criterio-risk-events:event-check 

Los términos ya estaban vigentes, así que no hizo falta registrar una aceptación nueva. Corrí el reporte con `--today 2026-11-25` y no hubo preguntas.

# Cada evento con su registro · Banco Bahía de Panamá Sintético · periodo 2026-11

**Entidad:** Banco Bahía de Panamá Sintético (155676543-2-2014) · **Fecha de corte:** 2026-11-25 · **Agente:** Casandra, versión 1.2.0 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Registrado fuera de plazo | EV-05 · Caída del canal digital: se descubrió el 2026-07-01 y se registró el 2026-08-20; la política da 30 días | 31,000,000.00 | 20 | `30-eventos/base_de_eventos.xlsx` fila 6 |
| 2 | Registrado fuera de plazo | EV-22 · Suplantación en el canal telefónico: se descubrió el 2026-06-10 y se registró el 2026-07-25; la política da 30 días | 7,400,000.00 | 15 | `30-eventos/base_de_eventos.xlsx` fila 11 |
| 3 | Evento incompleto | EV-03 · Error de liquidación: la base no trae causa | 4,300,000.00 | — | `30-eventos/base_de_eventos.xlsx` fila 4 |
| 4 | Evento incompleto | EV-12 · Cheque devuelto mal procesado: la base no trae monto | — | — | `30-eventos/base_de_eventos.xlsx` fila 10 |

El plazo de la política para registrar un evento es de 30 días desde que se descubre. De los 13 eventos de la base, 9 están completos y se registraron a tiempo. Todo lo que llegó se procesó.

El reporte completo, con la tabla de los 13 eventos, está en `estado-riesgos/155676543-2-2014-banco-bahia-de-panama-sintetico/eventos/2026-11/reporte-event-check.md`.

La corrida quedó registrada como `2026-11-25-event-check-1`. Lo mostrado está en `corridas/salida-event-check.md`.