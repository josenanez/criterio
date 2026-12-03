# /criterio-resilience:resilience-wake 

Hoy solo tocaba `resilience-scan` (documentos nuevos o la revisión semanal). Nadie dejó peticiones en Rostrum y los términos están vigentes.

No hay nada nuevo desde la corrida anterior. La ficha ya tenía todos los incidentes, la revisión y las pruebas, y el motor no dejó documentos sin llevar a ella. Siguen abiertas las dos señales del reporte. El inventario encontró archivos fuera de su carpeta, y no moví ninguno:
- **Listas de activos:** las dos de `50-escaneos/` irían a `00-referencia/`.
- **Revisión de INC-2026-51:** está en `80-revisiones/`, y el motor la pondría en `70-incidentes/`.

# Qué cambió en la respuesta · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-2026-51 → Supervisor Financiero: notificado el 2026-08-22T19:15, 1.2 horas después del plazo de 4 horas (Circular CNBS N° 018/2022, art. 21) | — | — | — | `00-referencia/matriz-notificaciones_2026-09-30.xlsx` fila 2 · `70-incidentes/INC-2026-51_notificacion_supervisor_2026-08-22.pdf, p. 1 (radicado SUP-584)` |
| 2 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-52: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-52_phishing-bloqueado_2026-09-05.pdf, p. 1` |

## El resultado

**En la ficha:** 2 incidentes, 1 revisiones posteriores y 2 pruebas.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal y su país? → Banco de Honduras (sintetizado), 9500000005 (sintética), HN, HNL
- ¿Qué periodo? → 2026-09, el trimestre cerrado
- ¿Registro los plazos de contención 4/8/24/48 horas y de revisión 5/10/15/20 días hábiles de POL-SEC-02? → Sí, tomados de 00-referencia/politicas-seguridad_2026-09-30.docx, sección 2 (POL-SEC-02)
- ¿Registro la matriz de notificaciones tal como está en 00-referencia/matriz-notificaciones_2026-09-30.xlsx? → Sí
- ¿Registro el calendario de continuidad de 00-referencia/calendario-continuidad_2026-09-30.xlsx? → Sí
- ¿Dónde guardo el estado? → estado-seguridad/9500000005-banco-de-honduras-sintetizado
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sin respuesta en esta sesión de prueba; no se marcó
- Los feriados de Honduras no están en los documentos; ¿cuáles aplican al conteo de días hábiles? → Sin respuesta en esta sesión; se contaron solo los fines de semana
- La matriz separa Supervisor Financiero (crítica) y CSIRT Sectorial (clientes afectados); la Circular CNBS N° 018/2022, art. 21 pide a ambos en cualquiera de los dos casos. ¿Cuál manda? → Sin respuesta en esta sesión; se aplicó la matriz tal cual

## Fuentes

- `00-referencia/matriz-notificaciones_2026-09-30.xlsx`
- `70-incidentes/INC-2026-51_notificacion_supervisor_2026-08-22.pdf, p. 1 (radicado SUP-584)`
- `70-incidentes/INC-2026-52_phishing-bloqueado_2026-09-05.pdf, p. 1`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

Registré las dos corridas con el caso 2026-09: `2026-10-15-resilience-scan-2` y `2026-10-15-resilience-wake-1`. No notifiqué a nadie, no moví ningún archivo y no abrí ningún archivo excluido; el motor no excluyó ninguno.