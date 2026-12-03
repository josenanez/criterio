# /criterio-resilience:resilience-scan 

Desde la instalación no llegó nada nuevo: el inventario no tiene documentos nuevos, cambiados ni borrados, y no excluyó nada. Revisé los 2 incidentes, la revisión y las 2 pruebas contra sus documentos, y la ficha ya los tiene tal como los dicen. Las dos señales son las mismas de la instalación.

# Qué cambió en la respuesta · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-2026-21 → Supervisor Financiero: notificado el 2026-08-22T19:15, 1.2 horas después del plazo de 4 horas (Resolución JM-42-2020, art. 19) | — | — | — | `00-referencia/matriz-notificaciones_2026-09-30.xlsx` fila 2 · `70-incidentes/INC-2026-21_notificacion_supervisor_2026-08-22.pdf` |
| 2 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-22: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-22_phishing-bloqueado_2026-09-05.pdf` |

## El resultado

**En la ficha:** 2 incidentes, 1 revisiones posteriores y 2 pruebas.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué plazos de contención y de revisión posterior aplican? → Los de POL-SEC-02, sección 2 de 00-referencia/politicas-seguridad_2026-09-30.docx: contención 4/8/24/48 horas y revisión 5/10/15/20 días hábiles (crítica/alta/media/baja).
- ¿Qué feriados de Guatemala se descuentan de los días hábiles? → Ni la política ni la normativa los traen; no se dieron. Solo se descuentan fines de semana.

## Fuentes

- `00-referencia/matriz-notificaciones_2026-09-30.xlsx`
- `70-incidentes/INC-2026-21_notificacion_supervisor_2026-08-22.pdf`
- `70-incidentes/INC-2026-22_phishing-bloqueado_2026-09-05.pdf`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-resilience-scan-1`. Esta pantalla quedó guardada en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-resilience-scan.md`. Notificar o programar la revisión de INC-2026-22 le corresponde a una persona.