# /criterio-security:security-scan 

Los términos siguen vigentes. La carpeta no trae credenciales, llaves ni respaldos, así que no se excluyó nada. Revisé los documentos nuevos de `10-controles/`, `20-accesos/` y `30-terceros/`, y la ficha del setup ya los tenía todos con su cita, así que no agregué nada. El inventario marca como fuera de lugar las listas de activos escaneados de `50-escaneos/`, que irían en `00-referencia/`, y la revisión del incidente en `80-revisiones/`, que iría en `70-incidentes/`; se procesan igual.

# Qué cambió en la seguridad · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `security-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una revisión de accesos decidió revocar o cambiar una cuenta y no hay fecha en que se ejecutó (`access_change_not_executed`) | SYS-GUA-02 · USR-202: la revisión del 2026-09-20 decidió «Revocar» y no hay fecha de ejecución; la cuenta figura «Activa» | — | — | 25 | `20-accesos/SYS-GUA-02_revision-accesos_2026-09-20.xlsx` fila 3 |
| 2 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.19 · Seguridad de la información en relaciones con proveedores: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Riesgo Terceros | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 3 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.24 · Planificación y preparación de gestión de incidentes: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | CSIRT Interno | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 4 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.8 · Gestión de vulnerabilidades técnicas: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Infraestructura TI | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |
| 5 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-GUA-02: la última evaluación es del 2026-01-10; tocaba el 2026-07-12 | — | — | 95 | `00-referencia/terceros_2026-09-30.xlsx` fila 3 · `30-terceros/PRV-GUA-02_evaluacion_2026-01-10.pdf, p. 1` |
| 6 | Una aceptación de riesgo pasó su fecha de revisión (`risk_acceptance_expired`) | RSK-SEG-21 · Autenticación simple en consola legacy interna: aceptado por CISO hasta el 2026-08-31, y no se volvió a revisar | — | CISO | 45 | `40-riesgos/registro-riesgos_2026-09-30.xlsx` fila 2 |
| 7 | La revisión de accesos de un sistema pasó su fecha, o no hay ninguna (`access_review_overdue`) | SYS-GUA-03: ninguna revisión de accesos registrada; la tabla pide una cada 183 días | — | Seguridad TI | — | `00-referencia/sistemas_2026-09-30.xlsx` fila 4 |
| 8 | La evaluación de seguridad de un tercero crítico pasó su fecha, o no hay ninguna (`third_party_assessment_overdue`) | PRV-GUA-03: tercero crítico sin ninguna evaluación de seguridad registrada; el registro pide una cada 366 días | — | — | — | `00-referencia/terceros_2026-09-30.xlsx` fila 4 |

## El resultado

**En la ficha:** 2 evidencias de controles, 2 revisiones de acceso y 2 evaluaciones de terceros.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué entidad, identificación fiscal, país y moneda? → Banco de Guatemala (sintetizado), 9200000002 (sintética: la exportación no la trae), GT, GTQ
- ¿Qué periodo? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → estado-seguridad/9200000002-banco-de-guatemala-sintetizado
- ¿Se deja la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida, sesión de prueba)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`
- `00-referencia/sistemas_2026-09-30.xlsx`
- `00-referencia/terceros_2026-09-30.xlsx`
- `20-accesos/SYS-GUA-02_revision-accesos_2026-09-20.xlsx`
- `30-terceros/PRV-GUA-02_evaluacion_2026-01-10.pdf, p. 1`
- `40-riesgos/registro-riesgos_2026-09-30.xlsx`

---

La corrida quedó registrada como `2026-10-15-security-scan-1`. La salida completa está en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-security-scan.md`.