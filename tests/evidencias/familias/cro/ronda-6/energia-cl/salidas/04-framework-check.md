# /criterio-risk-appetite:framework-check 

El marco de Energía del Maule Sintética tiene dos límites sin dueño y dos con la revisión vencida. La ficha no trae declaración de apetito, así que el reporte no puede decir cuándo la revisó la junta.

Los términos (versión 1.6) ya estaban vigentes, aceptados con la versión 1.3.0 del agente. No hizo falta registrar de nuevo la aceptación de José Francisco Ñáñez.

# El marco y la declaración · Energía del Maule Sintética · periodo 2026-11

**Entidad:** Energía del Maule Sintética (96512378-4) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Severo, versión 1.3.0 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-02 · Cobertura de caja a 90 días: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 3 |
| 2 | Un límite del marco no tiene dueño (`limit_without_owner`) | L-22 · Concentración de la generación en una planta: el límite no tiene un dueño que responda por él | — | — | — | `00-marco/limites.xlsx` fila 10 |
| 3 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-32 · Exposición en moneda extranjera: su revisión tocaba el 2026-05-31 | — | Tesorería | 178 | `00-marco/limites.xlsx` fila 11 |
| 4 | Un límite pasó su fecha de revisión (`limit_review_overdue`) | L-02 · Cobertura de caja a 90 días: su revisión tocaba el 2026-06-30 | — | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Declaración de apetito:** — · revisada por la junta el — · próxima revisión —.

| Límite | Métrica | Dueño | Próxima revisión |
|---|---|---|---|
| L-01 | Cartera vencida de clientes industriales | Gerencia comercial | 2027-03-31 |
| L-02 | Cobertura de caja a 90 días | — | 2026-06-30 |
| L-03 | Concentración en el mayor comprador de energía | Gerencia comercial | 2027-03-31 |
| L-04 | Pérdidas por conexiones ilegales sobre ingresos | Operaciones | 2027-06-30 |
| L-05 | Exposición a contrapartes sin garantía | Tesorería | 2027-06-30 |
| L-06 | Pérdidas operacionales sobre el patrimonio | Operaciones | 2027-06-30 |
| L-07 | Exposición al mayor proveedor de combustible | Tesorería | 2027-06-30 |
| L-12 | Cartera vencida de clientes residenciales | Gerencia comercial | 2027-03-31 |
| L-22 | Concentración de la generación en una planta | — | 2027-03-31 |
| L-32 | Exposición en moneda extranjera | Tesorería | 2026-05-31 |
| L-42 | Cupos de contraparte utilizados | Tesorería | 2027-06-30 |

Quién es el dueño de un límite y cuándo se revisa lo fija el marco: aquí se dice cuál falta o se venció.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-10.xlsx`: los 11 límites (L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-12, L-22, L-32 y L-42): ningún área reportó su exposición de 2026-11.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/limites.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-framework-check-1`, con 11 hallazgos. El reporte completo está en `apetito/2026-11/reporte-framework-check.md`. Lo que le mostré es el mismo reporte, pero agrupé en una sola línea las 11 líneas de "no se pudo procesar". En `corridas/salida-framework-check.md` guardé el reporte entero, con esas 11 líneas por separado.