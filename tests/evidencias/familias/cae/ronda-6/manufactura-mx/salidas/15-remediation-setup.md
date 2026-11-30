# /criterio-remediation:remediation-setup auditoria/MPB160512QR8-manufacturas-del-pacifico-sinteticas

Remedios ya está lista para Manufacturas del Pacífico Sintéticas (RFC MPB160512QR8, México, periodo 2026-11). El primer reporte trae 3 planes de acción por atender, y hay 4 señales más en otros reportes.

- **Configuración:** quedó en `.criterio/seguimiento/MPB160512QR8/config.json`. Usa los mismos valores que ya tenían los otros dos agentes de la familia y permite 2 reprogramaciones, según la sección «Seguimiento» de la metodología. No se publica en Rostrum.
- **Términos 1.6:** quedaron aceptados a nombre de José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-remediation-1.3.0-2026-11-24.md` y en `.pdf`.
- **Marca:** dejé `_CRITERIO_AUDITORIA.txt` en la carpeta de auditoría.
- **Ficha 2026-11:** procesé los 4 documentos de `30-seguimiento/`. Llevé a la ficha una evidencia (H-20) y dos hallazgos del auditor externo (RF-01 y RF-02).
- **Las otras 4 señales:** son un cierre sin evidencia, un riesgo aceptado sin escalar, un hallazgo externo fuera del registro y un hallazgo que vuelve. Las detallan `/criterio-remediation:closure-check` y `/criterio-remediation:committee-brief`.

# Los planes contra su fecha · Manufacturas del Pacífico Sintéticas · periodo 2026-11

**Entidad:** Manufacturas del Pacífico Sintéticas (MPB160512QR8) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Remedios, versión 1.3.0 · **Comando:** `action-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un plan de acción pasó su fecha sin la evidencia de su implementación ni la explicación documentada del atraso (norma 15.2) (`action_plan_overdue`) | H-03 · Cuentas privilegiadas sin revisión trimestral: venció el 2026-09-30 sin la evidencia de su implementación ni la explicación documentada del atraso (norma 15.2) | — | Gerencia de tecnología | 55 | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |
| 2 | Un hallazgo comunicado no tiene plan de acción, responsable o fecha (norma 15.1) (`action_plan_missing`) | H-02 · Materiales con más de tres años sin rotación ni revisión: comunicado el 2026-04-30 y sin responsable (norma 15.1) | — | — | — | `30-seguimiento/registro_hallazgos.xlsx` fila 4 |
| 3 | La fecha de un plan se corrió más veces de las que permite la metodología (`due_date_extended_repeatedly`) | H-03 · Cuentas privilegiadas sin revisión trimestral: su fecha se corrió 3 veces y la metodología permite 2 | — | Gerencia de tecnología | — | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |

## El resultado

**Reprogramaciones que permite la metodología:** 2.

| Hallazgo | Trabajo | Prioridad | Responsable | Fecha | Reprogramaciones | Evidencias |
|---|---|---|---|---|---|---|
| H-01 | TR-01 | Alta | Gerencia de planta | 2026-12-31 | 0 | 0 |
| H-02 | TR-01 | Media | — | 2026-12-15 | 0 | 0 |
| H-03 | TR-02 | Media | Gerencia de tecnología | 2026-09-30 | 3 | 0 |
| RF-01 | — | Media | Gestión humana | 2026-12-31 | 0 | 0 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-seguimiento/registro_hallazgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

## Cuándo vuelvo

Sin reloj: no creé la tarea programada porque necesita un sí explícito, y en esta prueba nadie podía darlo. Para correrlo a mano: `/criterio-remediation:remediation-wake`.

La corrida quedó registrada como `2026-11-24-remediation-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.