# /criterio-data-governance:glossary-check 

Los términos vigentes (versión 1.6) ya estaban aceptados a nombre de José Francisco Ñáñez el 2026-11-25. Esta corrida no hizo preguntas. El motor escribió el reporte que sigue.

# El glosario y el registro · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-03 · Fornecedores: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 4 · `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` |
| 2 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-32 · Beneficiários: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Diretoria comercial | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 9 · `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` |
| 3 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | ROPA-04 · Perfilamento comercial: el registro de operaciones de tratamiento no le asigna una base legal | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 5 |
| 4 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | ROPA-06 · Pesquisa de satisfação: el registro de operaciones de tratamiento no le asigna una base legal (dice «A definir») | — | — | — | `10-catalogo/registro-operacoes-tratamento-ropa.xlsx` fila 7 |
| 5 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Custo de aquisição»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 6 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Índice de rotatividade»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 7 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Margem operacional»: el informe lo usa y el glosario de negocio no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

| Término | Informe | En el glosario |
|---|---|---|
| Carteira vencida | `20-informes/informe_junta_2026-10.pdf` | sí |
| Clientes ativos | `20-informes/informe_junta_2026-10.pdf` | sí |
| Receita líquida | `20-informes/informe_junta_2026-10.pdf` | sí |
| Margem operacional | `20-informes/informe_junta_2026-10.pdf` | no |
| Depósitos | `20-informes/informe_junta_2026-10.pdf` | sí |
| Operações de crédito | `20-informes/informe_junta_2026-10.pdf` | sí |
| Custo de aquisição | `20-informes/informe_junta_2026-10.pdf` | no |
| Índice de satisfação | `20-informes/informe_junta_2026-10.pdf` | sí |
| Índice de rotatividade | `20-informes/informe_junta_2026-10.pdf` | no |

| Conjunto con datos personales | En el registro de operaciones |
|---|---|
| DS-01 · Clientes | sí |
| DS-03 · Fornecedores | no |
| DS-04 · Candidatos | sí |
| DS-32 · Beneficiários | no |

| Operación de tratamiento | Conjunto | Finalidad | Base legal |
|---|---|---|---|
| ROPA-01 · Gestão de clientes | DS-01 | Execução do contrato de conta | Execução de contrato (Art. 7º, V) |
| ROPA-02 · Recrutamento e seleção | DS-04 | Processo seletivo | Consentimento (Art. 7º, I) |
| ROPA-04 · Perfilamento comercial | DS-01 | Oferta de produtos por comportamento | — |
| ROPA-05 · Prevenção à fraude | DS-01 | Monitoramento de transações | Prevenção à fraude (Art. 11, II, g) |
| ROPA-06 · Pesquisa de satisfação | DS-01 | Pesquisa com clientes | A definir |
| ROPA-07 · Banco de talentos | DS-04 | Vagas futuras | Consentimento (Art. 7º, I) |

Lo que exige la ley de cada país sobre el registro de bases de datos personales y sobre las bases legales lo confirma el área: aquí se compara el catálogo con el registro de la organización y se dice qué operación no tiene base legal o plazo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo-dados-collibra.xlsx`
- `10-catalogo/registro-operacoes-tratamento-ropa.xlsx`
- `20-informes/informe_junta_2026-10.pdf`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-glossary-check-1`.