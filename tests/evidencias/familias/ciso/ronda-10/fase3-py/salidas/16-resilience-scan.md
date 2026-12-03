# /criterio-resilience:resilience-scan 

Los términos están vigentes. Desde la corrida anterior no hay documentos nuevos, cambiados ni borrados, y el motor no excluye ninguno. Los incidentes, la revisión y las pruebas ya estaban en la ficha y coinciden con sus documentos.

El inventario marca tres archivos fuera de lugar. Las dos listas de activos escaneados están en `50-escaneos/` y deberían ir en `00-referencia/`. La revisión de INC-2026-41 está en `80-revisiones/`, pero el motor dice que va en `70-incidentes/`. Moverlos lo decide una persona.

# Qué cambió en la respuesta · Banco de Paraguay (sintetizado) · periodo 2026-09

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

La corrida quedó registrada como `2026-10-15-resilience-scan-1`, y lo que se mostró quedó guardado en `corridas/salida-resilience-scan.md`.