# /criterio-risk-events:event-check 

Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-15. Usé el periodo 2026-09, que es el de la configuración, y la fecha de corte 2026-10-15.

# Cada evento con su registro · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `event-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Días | Cita |
|---|---|---|---|---|---|
| 1 | Evento registrado después del plazo de la política (`loss_event_registered_late`) | EVT-202 · Fraude externo: se descubrió el 2026-07-20 y se registró el 2026-08-04. La política da 5 días hábiles y vencía el 2026-07-27: 6 días hábiles tarde. | 740,000.00 | 6 | `30-eventos/eventos_2026-09-30.xlsx` fila 3 |

## El resultado

El plazo de la política para registrar un evento es de 5 días hábiles desde que se descubre.

| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |
|---|---|---|---|---|---|---|---|
| EVT-201 | Ejecución, entrega y gestión de procesos | Tesorería | 2026-05-12 | 2026-05-18 | 220,000 | — | — |
| EVT-202 | Fraude externo | Canales digitales | 2026-07-18 | 2026-08-04 | 740,000 | — | 6 |
| EVT-203 | Fraude externo | Canales digitales | 2026-08-10 | 2026-08-14 | 740,000 | — | — |
| EVT-204 | Interrupción del negocio y fallas de sistemas | Pagos y transferencias | 2026-09-02 | 2026-09-04 | 920,000 | — | — |

**No se pudo procesar:** nada, todo lo que llegó se procesó.
**Preguntas que hizo el agente:** ninguna.
**Fuentes:** `30-eventos/eventos_2026-09-30.xlsx`; F-01 (families/criterio-cro/FUENTES.es.md).

La corrida quedó registrada como `2026-10-15-event-check-1`. Lo que mostré está en `estado-riesgos/9200000002-banco-de-guatemala-sintetizado/corridas/salida-event-check.md`.

El motor no dejó el reporte en `<estado>/eventos/2026-09/reporte-event-check.md`. Lo imprimió en pantalla y no verifiqué si lo escribió en otra ruta. El archivo de salida lo armé yo, copiando el texto del reporte.