# /criterio-security:security-wake 

Esto me tocó hoy por la revisión semanal: un `security-scan`. Nadie dejó peticiones y los términos están vigentes.

No llegaron documentos nuevos. La ficha del periodo 2026-10 no existía, así que llevé a ella la evidencia de los controles, las revisiones de acceso y las evaluaciones de los terceros que ya estaban en la carpeta. Comprobé cada dato contra su documento.
Los archivos que están fuera de lugar en `50-escaneos/` y `80-revisiones/` son de las carpetas de vulnerabilidades y de respuesta, así que no le tocan a este agente.

# Qué cambió en la seguridad · Banco de Paraguay (sintetizado) · periodo 2026-10

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `security-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una revisión de accesos decidió revocar o cambiar una cuenta y no hay fecha en que se ejecutó (`access_change_not_executed`) | SYS-PAR-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y no hay fecha de ejecución; la cuenta figura «Activa» | — | — | 25 | `20-accesos/SYS-PAR-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.19 · Seguridad de la información en relaciones con proveedores: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Riesgo Terceros | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 3 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.24 · Planificación y preparación de gestión de incidentes: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | CSIRT Interno | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 4 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.8 · Gestión de vulnerabilidades técnicas: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Infraestructura TI | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |
| 5 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-PAR-02: la última evaluación es del 2026-01-10; tocaba el 2026-07-12 | — | — | 95 | `00-referencia/terceros_2026-09-30.xlsx` fila 3 · `30-terceros/PRV-PAR-02_evaluacion_2026-01-10.pdf, p. 1` |
| 6 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-41 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | — | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |
| 7 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | SYS-PAR-03: ninguna revisión de accesos registrada; la tabla pide una cada 183 días | — | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |
| 8 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-PAR-03: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 366 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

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
- `20-accesos/SYS-PAR-02_revision-accesos_2026-09-20.xlsx`
- `30-terceros/PRV-PAR-02_evaluacion_2026-01-10.pdf, p. 1`
- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

---

Las dos corridas quedaron registradas con el caso 2026-10: `2026-10-15-security-scan-2` y `2026-10-15-security-wake-1`.