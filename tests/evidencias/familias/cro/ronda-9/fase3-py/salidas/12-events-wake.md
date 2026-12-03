# /criterio-risk-events:events-wake 

Hoy solo tocaba la revisión de eventos de la semana (`events-scan`). No había peticiones abiertas y no llegaron documentos nuevos. Los términos ya estaban aceptados, así que no hubo que registrar la aceptación de José Francisco Ñáñez. Las dos actas del comité ya están en la ficha del periodo:
- **Acta del 2026-09-30:** acuerda una acción sobre KRI-41, el despliegue de biometría conductual.
- **Acta del 2026-06-30:** no acuerda ninguna acción sobre un indicador.

# Qué cambió en los eventos · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `events-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-402, EVT-403), del 2026-07-18 al 2026-08-10 | 1.036.000.000,00 | — | — | `30-eventos/eventos_2026-09-30.xlsx` fila 3 · `30-eventos/eventos_2026-09-30.xlsx` fila 4 |
| 2 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EVT-402 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04; la política da 5 días hábiles, y vencía el 2026-07-27: 6 días hábiles tarde | 518.000.000,00 | — | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

## El resultado

**Indicadores clave de riesgo:** 3 · **En alerta o en su límite:** 0 · **Eventos en la base:** 4 · **Acciones tomadas de las actas:** 1.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso `2026-10`:
- **events-scan:** `2026-10-15-events-scan-2`
- **events-wake:** `2026-10-15-events-wake-1`