# /criterio-risk-events:event-check 

Los términos ya estaban vigentes (v1.6, aceptada con la versión 1.8.0), así que no registré ninguna aceptación nueva.

# Cada evento con su registro · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.8.0 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EVT-102 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04; la política da 5 días hábiles, y vencía el 2026-07-27: 6 días hábiles tarde | 74,000,000.00 | — | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

## El resultado

**Plazo de la política para registrar un evento:** 5 días hábiles desde que se descubre.

| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |
|---|---|---|---|---|---|---|---|
| EVT-101 | Ejecución, entrega y gestión de procesos | Tesorería | 2026-05-12 | 2026-05-18 | 22,000,000 | — | — |
| EVT-102 | Fraude externo | Canales digitales | 2026-07-18 | 2026-08-04 | 74,000,000 | — | 6 |
| EVT-103 | Fraude externo | Canales digitales | 2026-08-10 | 2026-08-14 | 74,000,000 | — | — |
| EVT-104 | Interrupción del negocio y fallas de sistemas | Pagos y transferencias | 2026-09-02 | 2026-09-04 | 92,000,000 | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
La corrida quedó registrada como `2026-10-15-event-check-1`. La salida está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/corridas/salida-event-check.md`. El motor reportó 3 hallazgos en el registro, aunque el reporte muestra una sola señal.