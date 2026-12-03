# /criterio-security:security-wake 

Hoy tocaba solo `security-scan`, por la revisión semanal. Nadie dejó peticiones en el portal, y los términos ya estaban aceptados para la versión 2.2.0, así que no hubo que registrar la aceptación de José Francisco Ñáñez.

No hay documentos nuevos en la carpeta. Pasé a la ficha de 2026-10 los mismos documentos de 10-controles, 20-accesos y 30-terceros que ya estaban en la de 2026-09, y no hay nada excluido.

Tres archivos parecen estar en la carpeta equivocada: dos inventarios de activos en 50-escaneos, que irían en 00-referencia, y una revisión en 80-revisiones, que iría en 70-incidentes. Son de otros agentes (Guillermo, de vulnerabilidades, y Amparo, de respuesta a incidentes), así que no los toqué.

# Qué cambió en la seguridad · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `security-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una revisión de accesos decidió revocar o cambiar una cuenta y no hay fecha en que se ejecutó (`access_change_not_executed`) | SYS-ARG-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y no hay fecha de ejecución; la cuenta figura «Activa» | — | — | 25 | `20-accesos/SYS-ARG-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.19 · Seguridad de la información en relaciones con proveedores: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Riesgo Terceros | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 3 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.24 · Planificación y preparación de gestión de incidentes: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | CSIRT Interno | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 4 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.8 · Gestión de vulnerabilidades técnicas: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Infraestructura TI | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |
| 5 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-ARG-02: la última evaluación es del 2026-01-10; tocaba el 2026-07-12 | — | — | 95 | `00-referencia/terceros_2026-09-30.xlsx` fila 3 · `30-terceros/PRV-ARG-02_evaluacion_2026-01-10.pdf, p. 1` |
| 6 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-11 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | — | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |
| 7 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | SYS-ARG-03: ninguna revisión de accesos registrada; la tabla pide una cada 183 días | — | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |
| 8 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-ARG-03: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 366 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

## El resultado

**En la ficha:** 2 evidencias de controles, 2 revisiones de acceso y 2 evaluaciones de terceros.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`
- `00-referencia/sistemas_2026-09-30.xlsx`
- `00-referencia/terceros_2026-09-30.xlsx`
- `20-accesos/SYS-ARG-02_revision-accesos_2026-09-20.xlsx`
- `30-terceros/PRV-ARG-02_evaluacion_2026-01-10.pdf, p. 1`
- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

---

Las dos corridas quedaron registradas con el caso 2026-10: `2026-10-15-security-scan-2` y `2026-10-15-security-wake-1`.