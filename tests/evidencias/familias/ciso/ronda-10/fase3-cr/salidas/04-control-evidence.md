# /criterio-security:control-evidence 

Usé el periodo 2026-09, el trimestre cerrado. Ahí está la ficha con la evidencia de A.5.15 y A.8.13. 2026-10 no tiene ficha, y con ese periodo el reporte salía con los cinco controles sin evidencia.

# Los controles contra su evidencia · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Control implementado sin ninguna evidencia de que operó (`control_without_evidence`) | A.5.19 · Seguridad de la información en relaciones con proveedores | Riesgo Terceros | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 2 | Control implementado sin ninguna evidencia de que operó (`control_without_evidence`) | A.5.24 · Planificación y preparación de gestión de incidentes | CSIRT Interno | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 3 | Control implementado sin ninguna evidencia de que operó (`control_without_evidence`) | A.8.8 · Gestión de vulnerabilidades técnicas | Infraestructura TI | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |

## El resultado

| Control | Estado | Evidencias | La más reciente | Vence |
|---|---|---|---|---|
| 5.15 · Control de acceso | Implementado | 1 | 2026-09-30 | 2026-12-31 |
| 5.19 · Seguridad de la información en relaciones con proveedores | Implementado | 0 | — | — |
| 8.8 · Gestión de vulnerabilidades técnicas | Implementado | 0 | — | — |
| 8.13 · Respaldo de la información | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 5.24 · Planificación y preparación de gestión de incidentes | Implementado | 0 | — | — |

Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

La corrida quedó registrada como `2026-10-15-control-evidence-1`. El motor reportó 8 hallazgos en el registro; el reporte muestra tres.

La salida completa está en `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado/corridas/salida-control-evidence.md`.