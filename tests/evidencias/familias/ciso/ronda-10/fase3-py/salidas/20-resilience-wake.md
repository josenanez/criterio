# /criterio-resilience:resilience-wake 

Hoy solo tocaba el escaneo semanal de resiliencia (`resilience-scan`), y no había peticiones pendientes. Los términos ya estaban aceptados y vigentes, así que no se registró una aceptación nueva.

No llegaron documentos nuevos, pero la ficha de octubre (2026-10) no existía. Por eso el motor no veía las dos pruebas de continuidad y daba dos alertas falsas de pruebas vencidas. Copié a esa ficha los mismos registros de la de septiembre (2 incidentes, 1 revisión y 2 pruebas), y al volver a calcular las dos alertas desaparecieron. El reporte `continuity-tests` de 2026-10 que corrió antes hoy, en `resiliencia/2026-10/reporte-continuity-tests.md`, todavía muestra esas dos alertas. Hay que volver a correrlo.

---

# Qué cambió en la respuesta · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-2026-41 → Supervisor Financiero: notificado el 2026-08-22T19:15, 1.2 horas después del plazo de 4 horas (Resolución BCP N° 4/2021, art. 18) | — | — | — | `00-referencia/matriz-notificaciones_2026-09-30.xlsx` fila 2 · `70-incidentes/INC-2026-41_notificacion_supervisor_2026-08-22.pdf` |
| 2 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-42: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-42_phishing-bloqueado_2026-09-05.pdf, p. 1 (horas en -04:00)` |

## El resultado

**En la ficha:** 2 incidentes, 1 revisiones posteriores y 2 pruebas.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones_2026-09-30.xlsx`
- `70-incidentes/INC-2026-41_notificacion_supervisor_2026-08-22.pdf`
- `70-incidentes/INC-2026-42_phishing-bloqueado_2026-09-05.pdf, p. 1 (horas en -04:00)`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

- **Archivos fuera de lugar:** hay 3 archivos en carpetas que no les corresponden. Son las dos listas de activos escaneados de `50-escaneos/`, que irían en `00-referencia/`, y `80-revisiones/INC-2026-41_revision_2026-08-28.pdf`, que el motor ubica en `70-incidentes/`.
- **Archivos que no se abren:** el motor no encontró ninguno (credenciales, llaves o respaldos).
- **Corridas registradas:** quedaron registradas las dos, `2026-10-15-resilience-scan-2` y `2026-10-15-resilience-wake-1`.