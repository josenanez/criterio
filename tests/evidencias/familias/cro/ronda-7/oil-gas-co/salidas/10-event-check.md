# /criterio-risk-events:event-check 

Los términos (versión 1.6) estaban vigentes, así que no hizo falta registrar una aceptación nueva. No hubo preguntas en esta corrida.

# Cada evento con su registro · Petrolera de los Llanos Orientales Sintética · periodo 2026-11

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Registrado después del plazo (`loss_event_registered_late`) | EV-05 · Caída del SCADA de producción: se descubrió el 2026-07-01 y se registró el 2026-08-20; la política da 30 días | 31.000.000,00 | 20 | `30-eventos/base_de_eventos.xlsx` fila 6 |
| 2 | Registrado después del plazo (`loss_event_registered_late`) | EV-22 · Atentado contra el oleoducto: se descubrió el 2026-06-10 y se registró el 2026-07-25; la política da 30 días | 7.400.000,00 | 15 | `30-eventos/base_de_eventos.xlsx` fila 11 |
| 3 | Evento incompleto (`loss_event_incomplete`) | EV-03 · Error de facturación de regalías: la base no trae causa | 4.300.000,00 | — | `30-eventos/base_de_eventos.xlsx` fila 4 |
| 4 | Evento incompleto (`loss_event_incomplete`) | EV-12 · Bomba averiada sin reporte: la base no trae monto | — | — | `30-eventos/base_de_eventos.xlsx` fila 10 |

## El resultado

Plazo de la política para registrar un evento: 30 días desde que se descubre.

De los 13 eventos de la base, 4 traen alguna señal.

| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |
|---|---|---|---|---|---|---|---|
| EV-01 | Hurto de crudo | Transporte por oleoducto | 2026-03-10 | 2026-03-20 | 18,500,000 | — | — |
| EV-02 | Hurto de crudo | Transporte por oleoducto | 2026-08-02 | 2026-08-11 | 22,100,000 | — | — |
| EV-03 | Error de facturación de regalías | Tesorería | 2026-09-14 | 2026-09-30 | 4,300,000 | causa | — |
| EV-04 | Multa ambiental | Relaciones con las comunidades | 2026-10-03 | 2026-10-10 | 9,800,000 | — | — |
| EV-05 | Caída del SCADA de producción | Tecnología | 2026-07-01 | 2026-08-20 | 31,000,000 | — | 20 |
| EV-06 | Hurto de crudo | Estaciones de bombeo | 2026-05-04 | 2026-05-15 | 6,200,000 | — | — |
| EV-07 | Pago a proveedor errado | Facturación | 2025-06-01 | 2025-06-10 | 1,200,000 | — | — |
| EV-08 | Pago a proveedor errado | Facturación | 2026-02-01 | 2026-02-10 | 900,000 | — | — |
| EV-12 | Bomba averiada sin reporte | Estaciones de bombeo | 2026-09-02 | 2026-09-10 | — | monto | — |
| EV-22 | Atentado contra el oleoducto | Transporte por oleoducto | 2026-06-10 | 2026-07-25 | 7,400,000 | — | 15 |
| EV-321 | Faltante de repuestos en el almacén | Estaciones de bombeo | 2026-04-10 | 2026-04-15 | 2,300,000 | — | — |
| EV-322 | Faltante de repuestos en el almacén | Estaciones de bombeo | 2026-09-05 | 2026-09-10 | 2,700,000 | — | — |
| EV-42 | Sanción por tratamiento de datos | Relaciones con las comunidades | 2026-08-12 | 2026-08-21 | 12,000,000 | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/base_de_eventos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
La corrida quedó registrada como `2026-11-25-event-check-1`. El reporte está en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/eventos/2026-11/reporte-event-check.md`, y la salida tal cual en `corridas/salida-event-check.md`.

Un ajuste a lo que aparece arriba: el reporte del motor no trae la línea "De los 13 eventos de la base, 4 traen alguna señal". La agregué yo al resumir (la salida guardada en `corridas/salida-event-check.md` sí es la copia exacta del reporte). Los 13 y los 4 salen de contar las filas de la tabla.