# /criterio-data-governance:governance-scan 

Las políticas y el glosario llegaron en `00-marco/` y no en `00-referencia/`: el motor los procesó desde ahí. La ficha del periodo ya traía la política, sus periodicidades de revisión y los términos del balancete; la tabla de conservação la procesa el motor y no se copió.
La política de governança no trae su fecha de aprobación ni la de su próxima revisión, así que quedan vacías: le corresponde al área de datos completarlas.

# Qué cambió en el gobierno · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `governance-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-017 · Logs Autenticação App: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Segurança Cibernética | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `10-catalogo/ropa_2026-09-30.xlsx` |
| 2 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | OP-08 · Prevenção à fraude biométrica: el registro de operaciones de tratamiento no le asigna una base legal | — | — | — | `10-catalogo/ropa_2026-09-30.xlsx` fila 3 |
| 3 | Un conjunto conserva registros más tiempo del que fija la política para su tipo (`retention_exceeded`) | DS-017 · Logs Autenticação App: conserva registros desde el 2024-05-01, y la política fija 12 meses para «Logs de acesso digital»: todo lo anterior al 2025-10-15 pasó su plazo | — | Segurança Cibernética | 532 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `00-marco/conservacao_2026-09-30.xlsx` fila 4 |
| 4 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-015 · Carteira Crédito Imobiliário: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 3 |
| 5 | Una operación del registro de operaciones de tratamiento pasó la periodicidad de revisión que fija la política (`processing_review_overdue`) | OP-09 · Relatórios regulatórios BACEN: la operación se revisó el 2025-06-30 y la política pide revisar el registro cada 12 meses | — | — | 472 | `10-catalogo/ropa_2026-09-30.xlsx` fila 4 · `00-marco/politica-governanca-dados_2026-09-30.docx` |
| 6 | El registro de un conjunto en el catálogo pasó la periodicidad de revisión que fija la política (`catalog_review_overdue`) | DS-016 · Biometria Facial Onboarding: su registro en el catálogo se revisó el 2025-11-10 y la política pide revisarlo cada 6 meses | — | Diretoria Digital | 339 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 4 · `00-marco/politica-governanca-dados_2026-09-30.docx` |
| 7 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Provisão para Devedores Duvidosos»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/balancete_2026-09-30.xlsx` |
| 8 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Saldo Carteira Crédito Imobiliário»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/balancete_2026-09-30.xlsx` |
| 9 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Total de Clientes PF Ativos»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/balancete_2026-09-30.xlsx` |

## El resultado

**Conjuntos en el catálogo:** 4 · **Con datos personales:** 4 · **Políticas en la ficha:** 1 · **Términos de los informes:** 3.

## Lo que no se pudo procesar

- `00-marco/politica-governanca-dados_2026-09-30.docx`: Política Corporativa de Governança e Qualidade de Dados (Brasil): la ficha no trae su fecha de revisión

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal y su país? → Banco do Brasil Sul (sintetizado), 00000000000272 (sintética: la exportación no la trae), BR, en BRL
- ¿Qué periodo se procesa? → 2026-09, último mes del trimestre cerrado (2026-07 a 2026-09)
- ¿Se publica en Rostrum lo que encuentre? → Sí
- ¿Dónde guardo lo que encuentro? → estado-datos/00000000000272-banco-do-brasil-sul-sintetizado
- ¿Dejo la marca _CRITERIO_DATOS.txt en la carpeta? → Sí (respuesta sugerida)
- La política de governança e qualidade de dados no dice su fecha de aprobación ni la de su próxima revisión: ¿cuáles son? → Sin respuesta en esta sesión; quedan vacías en la ficha

## Fuentes

- `00-marco/conservacao_2026-09-30.xlsx`
- `00-marco/politica-governanca-dados_2026-09-30.docx`
- `10-catalogo/catalogo_2026-09-30.xlsx`
- `10-catalogo/ropa_2026-09-30.xlsx`
- `20-informes/balancete_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)