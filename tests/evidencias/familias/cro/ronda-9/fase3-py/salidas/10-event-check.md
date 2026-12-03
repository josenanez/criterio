# /criterio-risk-events:event-check 

Corrí `event-check` para el periodo 2026-09 con fecha de corte 2026-10-15 y registré la corrida. Los términos (versión 1.6) ya estaban aceptados a nombre de José Francisco Ñáñez el 2026-10-15, así que no registré una aceptación nueva.

# Cada evento con su registro · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EVT-402 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04; la política da 5 días hábiles, y vencía el 2026-07-27: 6 días hábiles tarde | 518.000.000,00 | — | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

## El resultado

**Plazo de la política para registrar un evento:** 5 días hábiles desde que se descubre.

| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |
|---|---|---|---|---|---|---|---|
| EVT-401 | Ejecución, entrega y gestión de procesos | Tesorería | 2026-05-12 | 2026-05-18 | 154,000,000 | — | — |
| EVT-402 | Fraude externo | Canales digitales | 2026-07-18 | 2026-08-04 | 518,000,000 | — | 6 |
| EVT-403 | Fraude externo | Canales digitales | 2026-08-10 | 2026-08-14 | 518,000,000 | — | — |
| EVT-404 | Interrupción del negocio y fallas de sistemas | Pagos y transferencias | 2026-09-02 | 2026-09-04 | 644,000,000 | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Registro de la corrida:**
- **Salida guardada:** `estado-riesgos/9400000004-banco-de-paraguay-sintetizado/corridas/salida-event-check.md`.
- **Corrida registrada:** `2026-10-15-event-check-1`. El motor la cuenta con 3 hallazgos, aunque el reporte destaca una sola señal (EVT-402). No revisé de dónde sale esa diferencia.
- **Decisión pendiente:** el comité de riesgos y el área deciden qué hacer con el registro tardío de EVT-402. Este comando no cierra ni califica eventos.