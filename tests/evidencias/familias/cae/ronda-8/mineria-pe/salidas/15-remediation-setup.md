# /criterio-remediation:remediation-setup auditoria/20608812345-minera-de-los-andes-centrales-sintetica

Remedios quedó configurada para Minera de los Andes Centrales Sintética. Hice la primera corrida con fecha de corte 2026-11-24: encontró 7 señales, y 3 de ellas salen en el reporte de abajo.

Configuración y aceptación:
- **Configuración:** `.criterio/seguimiento/20608812345/config.json`. La entidad, el país (PE, PEN), el periodo (2026-11), dónde se guarda el estado y que no se publique en Rostrum los tomé del setup de Justo. Que la fecha de un plan se pueda correr 2 veces sale de `00-referencia/metodologia-de-auditoria.pdf`, sección «Seguimiento».
- **Términos v1.6:** quedan aceptados por José Francisco Ñáñez el 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-remediation-1.5.0-2026-11-24.md` y `.pdf`.
- **Marca `_CRITERIO_AUDITORIA.txt`:** no la dejé, porque nadie respondió esa pregunta en esta sesión.

Procesé los 4 documentos de `30-seguimiento/`. A la ficha de 2026-11 fueron la evidencia de H-20 y los hallazgos RF-01 y RF-02 del auditor externo.

# Los planes contra su fecha · Minera de los Andes Centrales Sintética · periodo 2026-11

**Entidad:** Minera de los Andes Centrales Sintética (20608812345) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Remedios, versión 1.5.0 · **Comando:** `action-status`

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
| H-01 | TR-01 | Alta | Gerencia de la mina | 2026-12-31 | 0 | 0 |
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

Este reporte no incluye las otras 4 señales: un cierre sin evidencia, un hallazgo que vuelve, un riesgo aceptado sin escalar y un hallazgo externo fuera del registro. Las muestran `/criterio-remediation:closure-check` y `/criterio-remediation:committee-brief`.

**Cuándo vuelvo:** sin reloj, porque nadie respondió si programar la tarea diaria. Se corre a mano con `/criterio-remediation:remediation-wake`.

La corrida quedó registrada como `2026-11-24-remediation-setup-1`, y lo que se mostró está en `estado-auditoria/20608812345-minera-de-los-andes-centrales-sintetica/corridas/salida-remediation-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.