# /criterio-data-governance:glossary-check 

Términos vigentes (versión 1.6, ya aceptada), así que no hizo falta registrar una aceptación nueva. Hay dos señales abiertas: un conjunto con datos personales fuera del registro y una operación sin base legal.

# El glosario y el registro · Banco do Brasil Sul (sintetizado) · periodo 2026-10

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-017 · Logs Autenticação App: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | — | Segurança Cibernética | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `10-catalogo/ropa_2026-09-30.xlsx` |
| 2 | Una operación del registro de operaciones de tratamiento no tiene base legal (`processing_without_legal_basis`) | OP-08 · Prevenção à fraude biométrica: el registro de operaciones de tratamiento no le asigna una base legal | — | — | — | `10-catalogo/ropa_2026-09-30.xlsx` fila 3 |

## El resultado

| Conjunto con datos personales | En el registro de operaciones |
|---|---|
| DS-014 · Clientes PF Ativos | sí |
| DS-015 · Carteira Crédito Imobiliário | sí |
| DS-016 · Biometria Facial Onboarding | sí |
| DS-017 · Logs Autenticação App | no |

| Operación de tratamiento | Conjunto | Finalidad | Base legal |
|---|---|---|---|
| OP-07 ·  | DS-014 | Concessão e manutenção de crédito | Art. 7, V |
| OP-08 ·  | DS-016 | Prevenção à fraude biométrica | — |
| OP-09 ·  | DS-015 | Relatórios regulatórios BACEN | Art. 7, II |

Lo que exige la ley de cada país sobre el registro de bases de datos personales y sobre las bases legales lo confirma el área: aquí se compara el catálogo con el registro de la organización y se dice qué operación no tiene base legal o plazo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo_2026-09-30.xlsx`
- `10-catalogo/ropa_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-glossary-check-1`. La salida está en `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-glossary-check.md`.