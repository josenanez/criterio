# /criterio-risk-appetite:framework-check 

Los términos estaban vigentes (versión 1.6, ya aceptada), así que no hizo falta registrar la aceptación. El reporte de 2026-10, con corte 2026-10-15, salió con una señal sobre un límite y sin declaración de apetito en la ficha.

# El marco y la declaración · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.8.0 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | LIM-13 · Pérdida operativa en tesorería trimestral: su revisión tocaba el 2026-04-10 (la última fue el 2025-04-10, y el marco la pide cada 12 meses) | — | Gerencia Tesorería | 188 | `00-marco/limites_2026-09-30.xlsx` fila 4 |

## El resultado

**Declaración de apetito:** — · revisada por la junta el — · próxima revisión —.

| Límite | Métrica | Dueño | Próxima revisión |
|---|---|---|---|
| LIM-11 | Pérdida por fraude digital trimestral | Gerencia Digital | 2027-05-20 |
| LIM-12 | Pérdida por fallas de sistemas trimestral | VP Operaciones | 2027-05-20 |
| LIM-13 | Pérdida operativa en tesorería trimestral | Gerencia Tesorería | 2026-04-10 |

Quién es el dueño de un límite y cuándo se revisa lo fija el marco: aquí se dice cuál falta o se venció.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-11 · Pérdida por fraude digital trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-12 · Pérdida por fallas de sistemas trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-13 · Pérdida operativa en tesorería trimestral: ningún área reportó su exposición de 2026-10

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**La declaración de apetito sale vacía.** La ficha del periodo no trae ni la declaración ni la fecha de su última revisión por la junta. Por eso el reporte no puede decir si venció, y no lo inventé. Se llena al procesar `00-marco/` y `40-actas/` con `/criterio-risk-appetite:appetite-scan`.

**El comando no escribió el reporte en `<estado>/apetito/2026-10/`.** El motor imprimió el reporte en pantalla. No comprobé si guardó el archivo `reporte-framework-check.md`.

**La salida y la corrida quedaron guardadas.** La salida quedó en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/corridas/salida-framework-check.md`. La corrida quedó registrada como `2026-10-15-framework-check-1` y el motor contó 4 hallazgos.