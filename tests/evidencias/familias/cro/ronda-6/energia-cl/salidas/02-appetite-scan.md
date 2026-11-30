# /criterio-risk-appetite:appetite-scan 

Esta es la primera vez que se corre el scan, así que los 11 documentos de la carpeta aparecen como nuevos. La ficha del periodo 2026-10 ya traía la declaración de apetito y los tres excesos que aprobó el comité (L-04, L-06 y L-07), y todo eso coincide con los documentos. Sobre el límite L-03, el acta dice solo que el comité «toma nota del plan». Eso no es una aprobación del exceso, así que no lo registré como tal.

# Qué cambió en el apetito · Energía del Maule Sintética · periodo 2026-10

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.3.0 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-12 · Cartera vencida de clientes residenciales: la exposición de 2026-10 es 4.6 % y el límite máximo es 4; no hay plan de acción ni aprobación del exceso | 0,60 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 9 · `10-exposicion/exposicion_2026-10.xlsx` fila 9 |
| 2 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-01 · Cartera vencida de clientes industriales: la exposición de 2026-10 es 6.4 % y el límite máximo es 6; no hay plan de acción ni aprobación del exceso | 0,40 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 2 · `10-exposicion/exposicion_2026-10.xlsx` fila 2 |
| 3 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-04 · Continuidad de la operación de la red: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tecnología | — | `00-marco/matriz_de_riesgos.xlsx` fila 5 |
| 4 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-12 · Riesgo hidrológico: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Gerencia de generación | — | `00-marco/matriz_de_riesgos.xlsx` fila 8 |
| 5 | La declaración de apetito no tiene la revisión de la junta en el plazo que fija el marco (`appetite_statement_outdated`) | Declaración de apetito por riesgo: la junta la revisó el 2025-08-28, y el marco pide revisarla cada 12 meses: tocaba el 2026-08-28 | — | — | 89 | `00-marco/declaracion_de_apetito.pdf` |
| 6 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-02 · Cobertura de caja a 90 días: Tesorería reportó su exposición de 2026-10 el 2026-11-18, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 8 | `10-exposicion/exposicion_2026-10.xlsx` fila 3 |
| 7 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-42 · Cupos de contraparte utilizados: Tesorería reportó su exposición de 2026-10 el 2026-11-16, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 6 | `10-exposicion/exposicion_2026-10.xlsx` fila 12 |
| 8 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-02 · Cobertura de caja a 90 días: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 3 |
| 9 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-22 · Concentración de la generación en una planta: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 10 |
| 10 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-32 · Exposición en moneda extranjera: su revisión tocaba el 2026-05-31 | — | Tesorería | 178 | `00-marco/limites.xlsx` fila 11 |
| 11 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-02 · Cobertura de caja a 90 días: su revisión tocaba el 2026-06-30 | — | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Límites en el marco:** 11 · **Con exposición reportada:** 11 · **Excedidos:** 6 · **Riesgos altos o críticos en la matriz:** 6 · **Excesos aprobados en las actas:** 3.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/declaracion_de_apetito.pdf`
- `00-marco/limites.xlsx`
- `00-marco/matriz_de_riesgos.xlsx`
- `10-exposicion/exposicion_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-25-appetite-scan-1`, con 11 hallazgos. Lo que se muestra arriba está guardado tal cual en `estado-riesgos/96512378-4-energia-del-maule-sintetica/corridas/salida-appetite-scan.md`.