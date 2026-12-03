# /criterio-risk-events:pattern-check 

Periodo 2026-09 (el de la base de eventos más reciente), fecha de corte 2026-10-15. Los términos ya estaban vigentes, así que no hubo que registrar aceptación.

# Lo que se repite · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Agente:** Casandra, versión 1.8.0 · **Comando:** `pattern-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El mismo tipo de evento se repite en el mismo proceso dentro de la ventana de la política (`loss_event_repeated`) | «Fraude externo» en Canales digitales, por la misma causa (Phishing dirigido a banca móvil): 2 eventos a 30 días o menos uno del otro (EVT-102, EVT-103), del 2026-07-18 al 2026-08-10 | 148,000,000.00 | `30-eventos/eventos_2026-09-30.xlsx` filas 3 y 4 |

## El resultado

| Proceso | Tipo de evento | Eventos a 30 días o menos | Monto |
|---|---|---|---|
| Canales digitales | Fraude externo | EVT-102, EVT-103 | 148,000,000 |

Si un evento cambia la calificación de un riesgo lo decide el área de riesgos. Aquí solo se dice qué se repite y qué no está en la matriz.

**Lo que no se pudo procesar:** nada, todo se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `30-eventos/eventos_2026-09-30.xlsx` y F-01 (families/criterio-cro/FUENTES.es.md).

La corrida quedó registrada como `2026-10-15-pattern-check-1`. La salida completa está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/corridas/salida-pattern-check.md`.

Mostré la tabla del reporte sin la columna vacía «Responsable/Días» y con las notas de fuentes resumidas. El archivo guardado tiene el reporte entero, en su formato original.