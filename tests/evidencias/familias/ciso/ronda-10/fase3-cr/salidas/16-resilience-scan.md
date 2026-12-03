# /criterio-resilience:resilience-scan 

No llegó ningún documento nuevo, cambiado ni borrado desde la corrida anterior, y no hay nada excluido. La ficha del periodo ya tenía los incidentes, la revisión y las pruebas, y coincide con los documentos.

El inventario marca tres archivos que están en una carpeta distinta a la que les toca. Son las dos listas de activos escaneados que están en `50-escaneos/` y que irían a `00-referencia/`, y la revisión de INC-2026-31 que está en `80-revisiones/`, para la que el motor propone `70-incidentes/`. No los moví: dónde van lo decide una persona.

# Qué cambió en la respuesta · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `resilience-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una notificación que pide la matriz —al supervisor, a la autoridad de datos, a los clientes— se hizo tarde o no se hizo (`incident_notification_late`) | INC-2026-31 → Supervisor Financiero: notificado el 2026-08-22T19:15, 1.2 horas después del plazo de 4 horas (Acuerdo SUGEF 14-17, art. 15) | — | — | — | `00-referencia/matriz-notificaciones_2026-09-30.xlsx` fila 2 · `70-incidentes/INC-2026-31_notificacion_supervisor_2026-08-22.pdf` |
| 2 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-32: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-32_phishing-bloqueado_2026-09-05.pdf, p. 1` |

## El resultado

**En la ficha:** 2 incidentes, 1 revisiones posteriores y 2 pruebas.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal, país y moneda? → Banco de Costa Rica (sintetizado), 9300000003 (sintética), CR, CRC — dados por la persona
- ¿Periodo? → 2026-09, el trimestre cerrado — dado por la persona
- ¿Plazos de contención y de revisión posterior? → Los de POL-SEC-02: contención crítica 4 h, alta 8 h, media 24 h, baja 48 h; revisión crítica 5, alta 10, media 15, baja 20 días hábiles desde el cierre
- ¿Qué feriados de Costa Rica cuentan para los días hábiles? → Sin respuesta en esta sesión: holidays queda vacío y los días hábiles cuentan de lunes a viernes
- ¿Dónde se guarda el estado? → estado-seguridad/9300000003-banco-de-costa-rica-sintetizado — dado por la persona

## Fuentes

- `00-referencia/matriz-notificaciones_2026-09-30.xlsx`
- `70-incidentes/INC-2026-31_notificacion_supervisor_2026-08-22.pdf`
- `70-incidentes/INC-2026-32_phishing-bloqueado_2026-09-05.pdf, p. 1`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-resilience-scan-1`, con 2 hallazgos. Lo que se mostró arriba quedó guardado en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-resilience-scan.md`.