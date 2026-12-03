# /criterio-risk-events:pattern-check 

Se repite un tipo de evento en un mismo proceso, y el reporte no trae eventos fuera de la matriz. Los términos (versión 1.6) ya estaban vigentes y aceptados a nombre de José Francisco Ñáñez, así que no hizo falta registrarlos de nuevo.

# Lo que se repite · Banco de Guatemala (sintetizado) · periodo 2026-10

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-202, EVT-203), del 2026-07-18 al 2026-08-10 | 1,480,000.00 | — | — | `30-eventos/eventos_2026-09-30.xlsx` fila 3 · `30-eventos/eventos_2026-09-30.xlsx` fila 4 |

## El resultado

| Proceso | Tipo de evento | Eventos a 30 días o menos | Monto |
|---|---|---|---|
| Canales digitales | Fraude externo | EVT-202, EVT-203 | 1,480,000 |

Si un evento cambia la calificación de un riesgo lo decide el área de riesgos: aquí se dice qué se repite y qué no está en la matriz.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

- **Dónde quedó:** el reporte está en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado/eventos/2026-10/reporte-pattern-check.md`. La salida mostrada, tal cual, está en `corridas/salida-pattern-check.md` de esa misma carpeta.
- **Corrida registrada:** `2026-10-15-pattern-check-1`, con 3 hallazgos según el motor.
- **Sin preguntas:** no hubo ninguna que responder en esta sesión.