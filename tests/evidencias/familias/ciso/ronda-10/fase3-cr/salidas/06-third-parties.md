# /criterio-security:third-parties 

Nota previa: en `30-terceros/` hay dos PDF de evaluación, `PRV-COS-01_evaluacion_2026-08-15.pdf` y `PRV-COS-02_evaluacion_2026-01-10.pdf`. La ficha del periodo todavía no los registra, así que el reporte no los ve. `/criterio-security:security-scan` los lleva a la ficha. Este comando no los procesa.

# Los terceros críticos · Banco de Costa Rica (sintetizado) · periodo 2026-10

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-COS-01: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 183 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 2 |
| 2 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-COS-02: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 183 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 3 |
| 3 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-COS-03: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 366 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| PRV-COS-01 | Autorización y compensación | sí | 183 días | — | — | — |
| PRV-COS-02 | Hosting Cloud IaaS | sí | 183 días | — | — | — |
| PRV-COS-03 | Envío tokens autenticación | sí | 366 días | — | — | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/terceros_2026-09-30.xlsx`

---
El reporte está en `<estado>/seguridad/2026-10/reporte-third-parties.md` y la corrida quedó registrada como `2026-10-15-third-parties-1`.

Los términos de la versión 2.1.0 ya estaban aceptados con la aceptación del 2026-10-15 que figura en `.criterio/terminos/`, así que no registré ninguna otra. No hice preguntas.