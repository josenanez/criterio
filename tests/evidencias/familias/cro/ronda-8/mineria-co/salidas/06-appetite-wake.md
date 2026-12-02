# /criterio-risk-appetite:appetite-wake 

Hoy tocaba `appetite-scan`, la revisión semanal. No había documentos nuevos ni peticiones abiertas. La ficha de 2026-10 ya coincide con la declaración de apetito y con el acta del comité, así que no hubo nada que llevar a ella.

# Qué cambió en el apetito · Minera del Nordeste Antioqueño Sintética · periodo 2026-10

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.5.0 · **Comando:** `appetite-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una exposición sigue excedida y el plan de acción del exceso venció sin cerrarse (`breach_plan_overdue`) | L-51 · Cartera vencida de grandes clientes: la exposición de 2026-10 sigue excedida (9.4 frente a un límite máximo de 8) y el plan venció el 2026-10-20 sin cerrarse | 1,40 | Gerencia comercial | 36 | `00-marco/limites.xlsx` fila 10 · `10-exposicion/exposicion_2026-10.xlsx` fila 10 · `10-exposicion/planes_de_accion.xlsx` fila 3 |
| 2 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-12 · Cuentas por cobrar vencidas de oro en barras: la exposición de 2026-10 es 4.6 % y el límite máximo es 4; no hay plan de acción ni aprobación del exceso | 0,60 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 9 · `10-exposicion/exposicion_2026-10.xlsx` fila 9 |
| 3 | Una exposición supera su límite y no tiene plan de acción ni aprobación del exceso (`limit_breached_without_plan`) | L-01 · Cuentas por cobrar vencidas de compradores de concentrado: la exposición de 2026-10 es 6.4 % y el límite máximo es 6; no hay plan de acción ni aprobación del exceso | 0,40 | Gerencia comercial | — | `00-marco/limites.xlsx` fila 2 · `10-exposicion/exposicion_2026-10.xlsx` fila 2 |
| 4 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-04 · Continuidad de la operación de la planta: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Tecnología | — | `00-marco/matriz_de_riesgos.xlsx` fila 5 |
| 5 | Un riesgo calificado alto o crítico en la matriz no tiene límite ni indicador clave (`risk_without_limit`) | R-12 · Riesgo geotécnico del tajo: calificado Alto en la matriz, sin límite en el marco ni indicador clave que lo mida | — | Gerencia de planeación minera | — | `00-marco/matriz_de_riesgos.xlsx` fila 8 |
| 6 | La declaración de apetito no tiene la revisión de la junta en el plazo que fija el marco (`appetite_statement_outdated`) | Declaración de apetito por riesgo: la junta la revisó el 2025-08-28, y el marco pide revisarla cada 12 meses: tocaba el 2026-08-28 | — | — | 89 | `00-marco/declaracion_de_apetito.pdf` |
| 7 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-02 · Cobertura de caja a 90 días: Tesorería reportó su exposición de 2026-10 el 2026-11-18, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 8 | `10-exposicion/exposicion_2026-10.xlsx` fila 3 |
| 8 | Un área reportó su exposición después del plazo que fija el marco (`exposure_report_late`) | L-42 · Cupos de contraparte utilizados: Tesorería reportó su exposición de 2026-10 el 2026-11-16, y el marco da 10 días después del cierre: hasta el 2026-11-10 | — | Tesorería | 6 | `10-exposicion/exposicion_2026-10.xlsx` fila 13 |
| 9 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-02 · Cobertura de caja a 90 días: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 3 |
| 10 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-22 · Concentración de la producción en un tajo: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 11 |
| 11 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-32 · Exposición en moneda extranjera: su revisión tocaba el 2026-05-31 | — | Tesorería | 178 | `00-marco/limites.xlsx` fila 12 |
| 12 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-02 · Cobertura de caja a 90 días: su revisión tocaba el 2026-06-30 | — | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Límites en el marco:** 12 · **Con exposición reportada:** 12 · **Excedidos:** 7 · **Riesgos altos o críticos en la matriz:** 6 · **Excesos aprobados en las actas:** 3.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/declaracion_de_apetito.pdf`
- `00-marco/limites.xlsx`
- `00-marco/matriz_de_riesgos.xlsx`
- `10-exposicion/exposicion_2026-10.xlsx`
- `10-exposicion/planes_de_accion.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

Quedaron registradas las dos corridas, `2026-11-25-appetite-scan-2` y `2026-11-25-appetite-wake-1`, con el caso 2026-10. Hoy no tocaba ningún otro comando.