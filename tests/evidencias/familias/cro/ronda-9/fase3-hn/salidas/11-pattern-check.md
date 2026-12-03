# /criterio-risk-events:pattern-check 

Los términos (v1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar la aceptación. Asumí el periodo 2026-09, porque el argumento no traía uno.

# Lo que se repite · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-502, EVT-503), del 2026-07-18 al 2026-08-10 | 3,700,000.00 | — | — | `30-eventos/eventos_2026-09-30.xlsx` fila 3 · `30-eventos/eventos_2026-09-30.xlsx` fila 4 |

## El resultado

| Proceso | Tipo de evento | Eventos a 30 días o menos | Monto |
|---|---|---|---|
| Canales digitales | Fraude externo | EVT-502, EVT-503 | 3,700,000 |

Si un evento cambia la calificación de un riesgo lo decide el área de riesgos: aquí se dice qué se repite y qué no está en la matriz.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La salida quedó guardada en `estado-riesgos/9500000005-banco-de-honduras-sintetizado/corridas/salida-pattern-check.md`. La corrida quedó registrada como `2026-10-15-pattern-check-1`.