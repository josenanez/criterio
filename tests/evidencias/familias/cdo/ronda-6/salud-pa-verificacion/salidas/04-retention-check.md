# /criterio-data-governance:retention-check 

Los términos de esta versión ya estaban vigentes (los aceptó José Francisco Ñáñez el 2026-11-25), así que no hubo que registrar nada nuevo. A continuación va el reporte de las políticas y los plazos del periodo 2026-11.

# Las políticas y los plazos · Hospital del Istmo Sintético · periodo 2026-11

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Un conjunto conserva registros más tiempo del que fija la política (`retention_exceeded`) | DS-42 · Candidatos a prácticas: conserva registros desde el 2022-01-01, y la política fija 24 meses para «Candidatos»: todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 1059 | `10-catalogo/catalogo_datos.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 2 | Igual (`retention_exceeded`) | DS-04 · Candidatos: conserva registros desde el 2023-06-01, y la política fija 24 meses: todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 543 | `10-catalogo/catalogo_datos.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 3 | Una política pasó su fecha de revisión (`policy_review_overdue`) | Política de datos: su revisión tocaba el 2025-06-30 y no hay una versión posterior | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 4 | Igual (`policy_review_overdue`) | Política de conservación: su revisión tocaba el 2026-03-01 y no hay una versión posterior | — | 269 | `00-referencia/politica_de_conservacion.pdf` |

## El resultado

| Política | Aprobada | Revisión |
|---|---|---|
| Política de datos | 2024-06-30 | 2025-06-30 |
| Política de conservación | 2025-09-01 | 2026-03-01 |

| Conjunto | Tipo | Plazo | Registro más antiguo | Lo que vence antes del |
|---|---|---|---|---|
| DS-01 | Pacientes | 120 meses | 2018-03-01 | 2016-11-25 |
| DS-02 | Transaccional | 120 meses | 2017-01-01 | 2016-11-25 |
| DS-03 | Proveedores | 60 meses | 2023-01-01 | 2021-11-25 |
| DS-04 | Candidatos | 24 meses | 2023-06-01 | 2024-11-25 |
| DS-05 | Transaccional | 120 meses | 2020-01-01 | 2016-11-25 |
| DS-12 | Transaccional | 120 meses | 2024-01-01 | 2016-11-25 |
| DS-22 | Proveedores | 60 meses | 2024-01-01 | 2021-11-25 |
| DS-32 | Pacientes | 120 meses | 2022-01-01 | 2016-11-25 |
| DS-42 | Candidatos | 24 meses | 2022-01-01 | 2024-11-25 |

Qué se borra o se archiva lo decide el dueño del dato con la política: aquí solo se dice qué pasó su plazo.

**Lo que no se pudo procesar:** nada, todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `00-referencia/politica_de_conservacion.pdf`, `00-referencia/politica_de_datos.pdf`, `10-catalogo/catalogo_datos.xlsx`.

La corrida quedó registrada como `2026-11-25-retention-check-1`. La salida está en `corridas/salida-retention-check.md` y el reporte completo, en `gobierno/2026-11/reporte-retention-check.md`.