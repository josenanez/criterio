# /criterio-data-governance:retention-check 

**Las políticas y los plazos: seis señales abiertas, y la corrida quedó registrada.** Los términos 1.6 ya estaban vigentes, con aceptación registrada en la 1.5.1, así que no pedí aceptarlos de nuevo.

# Las políticas y los plazos · Banco Paulista Sintético · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Custodia 1.5.1 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Conserva registros más tiempo del que fija la política (`retention_exceeded`) | DS-42 · Candidatos a estágio: registros desde el 2022-01-01, y la política fija 24 meses para «Candidatos». Todo lo anterior al 2024-11-25 pasó su plazo | Gestão de pessoas | 1059 | `10-catalogo/catalogo-dados-collibra.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 2 | Ídem (`retention_exceeded`) | DS-04 · Candidatos: registros desde el 2023-06-01, con la misma política de 24 meses. Todo lo anterior al 2024-11-25 pasó su plazo | Gestão de pessoas | 543 | `10-catalogo/catalogo-dados-collibra.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 3 | Operación de tratamiento sin plazo de conservación (`processing_without_retention_term`) | ROPA-05 · Prevenção à fraude: dice «Indefinido» | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 6 |
| 4 | Ídem (`processing_without_retention_term`) | ROPA-07 · Banco de talentos: dice «Indeterminado» | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 8 |
| 5 | Política pasó su fecha de revisión (`policy_review_overdue`) | Política de dados: su revisión tocaba el 2025-06-30 y no hay versión posterior | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 6 | Política pasó su fecha de revisión (`policy_review_overdue`) | Política de conservação: su revisión tocaba el 2026-03-01 y no hay versión posterior | — | 269 | `00-referencia/politica_de_conservacion.pdf` |

## El resultado

| Política | Aprobada | Revisión | Documento |
|---|---|---|---|
| Política de dados | 2024-06-30 | 2025-06-30 | `00-referencia/politica_de_datos.pdf` |
| Política de conservação | 2025-09-01 | 2026-03-01 | `00-referencia/politica_de_conservacion.pdf` |

| Conjunto | Tipo | Plazo | Registro más antiguo | Lo que vence antes del |
|---|---|---|---|---|
| DS-01 | Clientes | 120 meses | 2018-03-01 | 2016-11-25 |
| DS-02 | Transacional | 120 meses | 2017-01-01 | 2016-11-25 |
| DS-03 | Fornecedores | 60 meses | 2023-01-01 | 2021-11-25 |
| DS-04 | Candidatos | 24 meses | 2023-06-01 | 2024-11-25 |
| DS-05 | Transacional | 120 meses | 2020-01-01 | 2016-11-25 |
| DS-12 | Transacional | 120 meses | 2024-01-01 | 2016-11-25 |
| DS-22 | Fornecedores | 60 meses | 2024-01-01 | 2021-11-25 |
| DS-32 | Clientes | 120 meses | 2022-01-01 | 2016-11-25 |
| DS-42 | Candidatos | 24 meses | 2022-01-01 | 2024-11-25 |

| Operación de tratamiento | Conjunto | Plazo de conservación |
|---|---|---|
| ROPA-01 · Gestão de clientes | DS-01 | 120 meses |
| ROPA-02 · Recrutamento e seleção | DS-04 | 24 meses |
| ROPA-04 · Perfilamento comercial | DS-01 | 12 meses |
| ROPA-05 · Prevenção à fraude | DS-01 | Indefinido |
| ROPA-06 · Pesquisa de satisfação | DS-01 | 6 meses |
| ROPA-07 · Banco de talentos | DS-04 | Indeterminado |

Qué se borra o se archiva lo decide el dueño del dato con la política: aquí se dice qué pasó su plazo.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `00-referencia/politica_de_conservacion.pdf`
- `00-referencia/politica_de_datos.pdf`
- `10-catalogo/catalogo-dados-collibra.xlsx`
- `10-catalogo/registro-operacoes-tratamento-ropa.xlsx`
- Fuentes técnicas: F-01 (`families/criterio-cdo/FUENTES.es.md`)

---
**Corrida registrada:** `2026-11-25-retention-check-1` (17 hallazgos). El reporte está en `estado-datos/12345678000190-banco-paulista-sintetico/gobierno/2026-11/reporte-retention-check.md` y la salida, en `…/corridas/salida-retention-check.md`.

Mi resumen de arriba sale del reporte del motor, que quedó guardado tal cual como salida de la corrida. Ahí dejé fuera la línea de cierre, la de la corrida registrada, porque el registro se hizo después.