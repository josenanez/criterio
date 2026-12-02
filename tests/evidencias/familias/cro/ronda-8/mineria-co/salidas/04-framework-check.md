# /criterio-risk-appetite:framework-check 

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no hizo falta registrar una aceptación nueva. El reporte señala una declaración de apetito sin la revisión de la junta en plazo, dos límites sin dueño y dos límites con la revisión vencida.

# El marco y la declaración · Minera del Nordeste Antioqueño Sintética · periodo 2026-10

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Agente:** Severo 1.5.0 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `appetite_statement_outdated` | La junta revisó la declaración de apetito el 2025-08-28. El marco pide revisarla cada 12 meses, así que tocaba el 2026-08-28. | — | 89 | `00-marco/declaracion_de_apetito.pdf` |
| 2 | `limit_without_owner` | L-02 · Cobertura de caja a 90 días: el límite no tiene dueño. | — | — | `00-marco/limites.xlsx` fila 3 |
| 3 | `limit_without_owner` | L-22 · Concentración de la producción en un tajo: el límite no tiene dueño. | — | — | `00-marco/limites.xlsx` fila 11 |
| 4 | `limit_review_overdue` | L-32 · Exposición en moneda extranjera: su revisión tocaba el 2026-05-31. | Tesorería | 178 | `00-marco/limites.xlsx` fila 12 |
| 5 | `limit_review_overdue` | L-02 · Cobertura de caja a 90 días: su revisión tocaba el 2026-06-30. | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Declaración de apetito:** revisada por la junta el 2025-08-28 · próxima revisión 2026-08-28.

| Límite | Métrica | Dueño | Próxima revisión |
|---|---|---|---|
| L-01 | Cuentas por cobrar vencidas de compradores de concentrado | Gerencia comercial | 2027-03-31 |
| L-02 | Cobertura de caja a 90 días | — | 2026-06-30 |
| L-03 | Concentración en el mayor comprador de concentrado | Gerencia comercial | 2027-03-31 |
| L-04 | Pérdidas por hurto de mineral sobre ingresos | Operaciones | 2027-06-30 |
| L-05 | Exposición a contrapartes sin garantía | Tesorería | 2027-06-30 |
| L-06 | Pérdidas operacionales sobre el patrimonio | Operaciones | 2027-06-30 |
| L-07 | Exposición al mayor contratista de transporte | Tesorería | 2027-06-30 |
| L-12 | Cuentas por cobrar vencidas de oro en barras | Gerencia comercial | 2027-03-31 |
| L-51 | Cartera vencida de grandes clientes | Gerencia comercial | 2027-03-31 |
| L-22 | Concentración de la producción en un tajo | — | 2027-03-31 |
| L-32 | Exposición en moneda extranjera | Tesorería | 2026-05-31 |
| L-42 | Cupos de contraparte utilizados | Tesorería | 2027-06-30 |

Quién es el dueño de un límite y cuándo se revisa lo fija el marco: aquí se dice cuál falta o se venció.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `00-marco/declaracion_de_apetito.pdf`, `00-marco/limites.xlsx`, F-01 y F-10.

El reporte completo está en `estado-riesgos/900555476-minera-del-nordeste-antioqueno-sintetica/apetito/2026-10/reporte-framework-check.md`. La salida está en `corridas/salida-framework-check.md` y la corrida quedó registrada como `2026-11-25-framework-check-1`.