# /criterio-resilience:resilience-wake 

Hoy solo tocaba la revisión semanal (`resilience-scan`). No había peticiones abiertas en Rostrum, los términos están vigentes y nada quedó excluido. No llegaron documentos nuevos ni cambiados: los dos incidentes, la revisión y las dos pruebas ya estaban en la ficha del periodo. El inventario marca tres archivos que están en una carpeta distinta de la que les corresponde: dos de `50-escaneos/` irían en `00-referencia/` y la revisión de `80-revisiones/` iría en `70-incidentes/`. Moverlos lo decide una persona.

# Qué cambió en la respuesta · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.2.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-2026-11 → Supervisor Financiero: notificado el 2026-08-22T19:15, 1.2 horas después del plazo de 4 horas (Comunicación BCRA A 7724, art. 14) | — | — | — | `00-referencia/matriz-notificaciones_2026-09-30.xlsx` fila 2 · `70-incidentes/INC-2026-11_notificacion_supervisor_2026-08-22.pdf` |
| 2 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-12: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-12_phishing-bloqueado_2026-09-05.pdf` |

## El resultado

**En la ficha:** 2 incidentes, 1 revisiones posteriores y 2 pruebas.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones_2026-09-30.xlsx`
- `70-incidentes/INC-2026-11_notificacion_supervisor_2026-08-22.pdf`
- `70-incidentes/INC-2026-12_phishing-bloqueado_2026-09-05.pdf`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

Quedaron registradas dos corridas con caso 2026-09: `2026-10-15-resilience-scan-2` y `2026-10-15-resilience-wake-1`.