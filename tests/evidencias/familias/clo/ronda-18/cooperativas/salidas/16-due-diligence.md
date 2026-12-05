# /criterio-compliance:due-diligence 

# La debida diligencia · Cooperativa Sierra Alta · periodo 2026-10

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez.

**Entidad:** Cooperativa Sierra Alta (1790012345001) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 2.0.0

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `screening_overdue` | Cliente Corporativo Uno (800002040): la última consulta en listas restrictivas es del 2026-04-30, hace 159 días | 159 | `50-diligencia/terceros.csv` fila 2 |
| 2 | `aml_alert_unattended` | La alerta AL-04 de 800002040 lleva 66 días abierta sin gestión; la política da 30 | 36 | `50-diligencia/alertas.csv` fila 5 |

## El resultado

- **Terceros:** 4 (alto: 1, bajo: 1, medio: 2).
- **Personas expuestas políticamente:** 1.
- **Alertas abiertas:** 3.

Todo lo que llegó se procesó, y el motor no hizo preguntas en esta corrida. La decisión de vincular, mantener o reportar es de la persona.

## Fuentes

- `50-diligencia/alertas.csv`
- `50-diligencia/terceros.csv`

## Corrida registrada

- La salida quedó en `estado-legal/1790012345001-cooperativa-sierra-alta/corridas/salida-due-diligence.md`.
- La corrida quedó registrada como `2026-10-06-due-diligence-1`.
- El motor devolvió `"hallazgos": 7` al registrarla, pero el reporte solo muestra 2 señales. No sé a qué corresponde esa diferencia, así que no la interpreté y conviene revisarla.