# /criterio-remediation:action-status 

Los términos vigentes (versión 1.6) ya estaban aceptados en la configuración, así que no registré ninguna aceptación nueva. Hay tres señales abiertas, y las conclusiones son del responsable de auditoría.

# Los planes contra su fecha · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Agente:** Remedios, versión 1.3.0

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `action_plan_overdue` | H-03 · Cuentas privilegiadas sin revisión trimestral: venció el 2026-09-30 sin la evidencia de su implementación ni la explicación documentada del atraso (norma 15.2) | Gerencia de tecnología | 55 | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |
| 2 | `action_plan_missing` | H-02 · Materiales con más de tres años sin rotación ni revisión: comunicado el 2026-04-30 y sin responsable (norma 15.1) | — | — | `30-seguimiento/registro_hallazgos.xlsx` fila 4 |
| 3 | `due_date_extended_repeatedly` | H-03 · Cuentas privilegiadas sin revisión trimestral: su fecha se corrió 3 veces y la metodología permite 2 | Gerencia de tecnología | — | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |

## El resultado

**Reprogramaciones que permite la metodología:** 2.

| Hallazgo | Trabajo | Prioridad | Responsable | Fecha | Reprogramaciones | Evidencias |
|---|---|---|---|---|---|---|
| H-01 | TR-01 | Alta | Gerencia de planta | 2026-12-31 | 0 | 0 |
| H-02 | TR-01 | Media | — | 2026-12-15 | 0 | 0 |
| H-03 | TR-02 | Media | Gerencia de tecnología | 2026-09-30 | 3 | 0 |
| RF-01 | — | Media | Gestión humana | 2026-12-31 | 0 | 0 |

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `30-seguimiento/registro_hallazgos.xlsx`; F-01 (families/criterio-cae/FUENTES.es.md).

La corrida quedó registrada como `2026-11-24-action-status-1`. Guardé lo mostrado en `estado-auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas/corridas/salida-action-status.md`. El reporte del motor está en `seguimiento/2026-11/reporte-action-status.md`, en la misma carpeta de estado.