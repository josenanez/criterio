# /criterio-data-governance:governance-wake 

Hoy solo tocaba `governance-scan`, por la revisión semanal. No había peticiones abiertas en Rostrum y los términos están vigentes. No llegaron documentos nuevos ni cambiados, y la ficha del periodo ya tenía las políticas, los plazos y los términos, así que no hubo que agregar nada. El motor volvió a calcular las señales.

# Qué cambió en el gobierno · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `governance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-03 · Fornecedores: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 4 · `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` |
| 2 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-32 · Beneficiários: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Diretoria comercial | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 9 · `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` |
| 3 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | ROPA-04 · Perfilamento comercial: el registro de operaciones de tratamiento no le asigna una base legal | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 5 |
| 4 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | ROPA-06 · Pesquisa de satisfação: el registro de operaciones de tratamiento no le asigna una base legal (dice «A definir») | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 7 |
| 5 | Un conjunto conserva registros más tiempo del que fija la política para su tipo (`retention_exceeded`) | DS-42 · Candidatos a estágio: conserva registros desde el 2022-01-01, y la política fija 24 meses para «Candidatos»: todo lo anterior al 2024-11-25 pasó su plazo | — | Gestão de pessoas | 1059 | `10-catalogo/catalogo-dados-collibra.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 6 | Un conjunto conserva registros más tiempo del que fija la política para su tipo (`retention_exceeded`) | DS-04 · Candidatos: conserva registros desde el 2023-06-01, y la política fija 24 meses para «Candidatos»: todo lo anterior al 2024-11-25 pasó su plazo | — | Gestão de pessoas | 543 | `10-catalogo/catalogo-dados-collibra.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 7 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Movimentações: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 3 |
| 8 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagamentos a fornecedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 7 |
| 9 | Una operación del registro de operaciones de tratamiento no fija cuánto se conservan sus datos (`processing_without_retention_term`) | ROPA-05 · Prevenção à fraude: el registro de operaciones de tratamiento no fija cuánto se conservan sus datos (dice «Indefinido») | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 6 |
| 10 | Una operación del registro de operaciones de tratamiento no fija cuánto se conservan sus datos (`processing_without_retention_term`) | ROPA-07 · Banco de talentos: el registro de operaciones de tratamiento no fija cuánto se conservan sus datos (dice «Indeterminado») | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 8 |
| 11 | Una política de datos o de conservación pasó su fecha de revisión (`policy_review_overdue`) | Política de dados: su revisión tocaba el 2025-06-30 y no hay una versión posterior | — | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 12 | Una política de datos o de conservación pasó su fecha de revisión (`policy_review_overdue`) | Política de conservação: su revisión tocaba el 2026-03-01 y no hay una versión posterior | — | — | 269 | `00-referencia/politica_de_conservacion.pdf` |
| 13 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Fornecedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 4 |
| 14 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos com fornecedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 8 |
| 15 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Custo de aquisição»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 16 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Índice de rotatividade»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 17 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Margem operacional»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

**Conjuntos en el catálogo:** 9 · **Con datos personales:** 4 · **Políticas en la ficha:** 2 · **Términos de los informes:** 9.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica_de_conservacion.pdf`
- `00-referencia/politica_de_datos.pdf`
- `10-catalogo/catalogo-dados-collibra.xlsx`
- `10-catalogo/registro-operacoes-tratamento-ropa.xlsx`
- `20-informes/informe_junta_2026-10.pdf`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

Las dos corridas quedaron registradas: `2026-11-25-governance-scan-2` y `2026-11-25-governance-wake-1`.