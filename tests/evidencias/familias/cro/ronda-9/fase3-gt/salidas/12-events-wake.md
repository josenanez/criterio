# /criterio-risk-events:events-wake 

Hoy tocaba `events-scan` para Banco de Guatemala (sintetizado) por la revisión semanal. No había peticiones abiertas en Rostrum. No llegaron documentos nuevos, cambiados ni borrados. Las dos actas ya estaban en la ficha de 2026-09.

---

# Qué cambió en los eventos · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `events-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-22 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |
| 2 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-202, EVT-203), del 2026-07-18 al 2026-08-10 | 1,480,000.00 | — | — | `30-eventos/eventos_2026-09-30.xlsx` fila 3 · `30-eventos/eventos_2026-09-30.xlsx` fila 4 |
| 3 | Un evento se registró después del plazo de la política desde que se descubrió (`loss_event_registered_late`) | EVT-202 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04; la política da 5 días hábiles, y vencía el 2026-07-27: 6 días hábiles tarde | 740,000.00 | — | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

## El resultado

**Indicadores clave de riesgo:** 3 · **En alerta o en su límite:** 2 · **Eventos en la base:** 4 · **Acciones tomadas de las actas:** 1.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Dejé registradas las dos corridas, `2026-10-15-events-scan-2` y `2026-10-15-events-wake-1`.