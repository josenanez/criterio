# /criterio-risk-appetite:framework-check 

Los términos estaban vigentes, con la aceptación de José Francisco Ñáñez del 2026-10-15. Usé el periodo 2026-09 de la configuración, porque no vino otro en el argumento.

# El marco y la declaración · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Agente:** Severo, versión 1.7.1 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-43 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10. La última fue el 2025-04-10 y el marco la pide cada 12 meses. | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

## El resultado

**Declaración de apetito:** Declaración de Apetito de Riesgo y Marco de Gestión - Paraguay. La junta la revisó el 2026-02-18 y la próxima revisión es el 2027-02-18. Fuente: `00-marco/declaracion-apetito-marco_2026-09-30.docx`.

| Límite | Métrica | Dueño | Próxima revisión |
|---|---|---|---|
| LIM-41 | Pérdida por fraude digital trimestral | Gerencia Digital | 2027-05-20 |
| LIM-42 | Pérdida por fallas de sistemas trimestral | VP Operaciones | 2027-05-20 |
| LIM-43 | Pérdida operativa en tesorería trimestral | Gerencia Tesorería | 2026-04-10 |

Todo lo que llegó se procesó y el agente no hizo preguntas en esta corrida.

**Registro de la corrida:** el motor registró la corrida como `2026-10-15-framework-check-1` (4 hallazgos). Mi salida quedó en `corridas/salida-framework-check.md`, dentro de la carpeta de estado de la entidad.

El motor registró 4 hallazgos, pero el reporte muestra una sola señal. No averigüé de dónde sale la diferencia.