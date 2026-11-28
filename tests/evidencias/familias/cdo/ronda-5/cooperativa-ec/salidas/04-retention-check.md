# /criterio-data-governance:retention-check 

Términos vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25). Dos conjuntos de candidatos pasaron su plazo de conservación y las dos políticas tienen la revisión vencida. Archivar o borrar lo decide el dueño del dato.

# Las políticas y los plazos · Cooperativa de Ahorro Tungurahua Sintética · periodo 2026-11

**Entidad:** Cooperativa de Ahorro Tungurahua Sintética (1790765432001) · **Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.2.0 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `retention_exceeded` | DS-42 · Candidatos a prácticas: conserva registros desde el 2022-01-01 y la política fija 24 meses para «Candidatos»; todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 1059 | `10-catalogo/catalogo_datos.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 2 | `retention_exceeded` | DS-04 · Candidatos: conserva registros desde el 2023-06-01; todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 543 | `10-catalogo/catalogo_datos.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 3 | `policy_review_overdue` | Política de datos: su revisión tocaba el 2025-06-30 y no hay versión posterior | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 4 | `policy_review_overdue` | Política de conservación: su revisión tocaba el 2026-03-01 y no hay versión posterior | — | 269 | `00-referencia/politica_de_conservacion.pdf` |

Los demás siete conjuntos (DS-01, 02, 03, 05, 12, 22 y 32) están dentro de su plazo. Todo lo que llegó se procesó.

El reporte completo está en `gobierno/2026-11/reporte-retention-check.md`. La salida quedó en `corridas/salida-retention-check.md` y la corrida se registró como `2026-11-25-retention-check-1`.