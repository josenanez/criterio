# /criterio-risk-events:pattern-check 

Los términos 1.6 ya estaban vigentes (aceptados en 1.7.1), así que no registré ninguna aceptación nueva. Corrí el reporte con `--today 2026-10-15`.

# Lo que se repite · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-302, EVT-303), del 2026-07-18 al 2026-08-10 | 74.000.000,00 | — | — | `30-eventos/eventos_2026-09-30.xlsx` fila 3 · `30-eventos/eventos_2026-09-30.xlsx` fila 4 |

## El resultado

| Proceso | Tipo de evento | Eventos a 30 días o menos | Monto |
|---|---|---|---|
| Canales digitales | Fraude externo | EVT-302, EVT-303 | 74,000,000 |

Si un evento cambia la calificación de un riesgo lo decide el área de riesgos: aquí se dice qué se repite y qué no está en la matriz.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-eventos/eventos_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La salida quedó en `estado-riesgos/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-pattern-check.md`. La corrida quedó registrada como `2026-10-15-pattern-check-1`.