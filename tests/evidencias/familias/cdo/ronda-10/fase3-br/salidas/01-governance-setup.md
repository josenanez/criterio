# /criterio-data-governance:governance-setup datos/00000000000272-banco-do-brasil-sul-sintetizado

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

**Carpeta:** 1. `datos/00000000000272-banco-do-brasil-sul-sintetizado`. Tiene `10-catalogo/` y `20-informes/`. Era la única candidata, así que tomé la del argumento.

**Estructura:** te la dejo solo como sugerencia; no moví ni renombré nada. La política está en `00-marco/` y lo recomendado es `00-referencia/`. Los resultados de calidad están en `40-qualidade/` y lo recomendado es `30-calidad/`. No hace falta cambiarlas, porque el motor reconoce `00-marco/`, `30-linhagem/` y `40-qualidade/` como equivalentes.

**Respuestas** (de la persona y de los documentos):
- **Entidad:** Banco do Brasil Sul (sintetizado), identificación fiscal 00000000000272 (sintética), BR, en BRL.
- **Periodo:** 2026-09, del trimestre 2026-07 a 2026-09. Fecha de corte: 2026-10-15.
- **Rostrum:** sí se publica.
- **Estado:** `estado-datos/00000000000272-banco-do-brasil-sul-sintetizado`.
- **Tolerancia:** 0,5 %. Sale del numeral 1 de la política de governança e qualidade de dados.
- **Términos:** versión 1.6, mostrados tal cual. Los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.6.0-2026-10-15.md` y en su `.pdf`.
- **Marca:** sí, como respuesta sugerida. `_CRITERIO_DATOS.txt` quedó en la carpeta de la entidad.
- **Configuración:** `.criterio/gobierno/00000000000272/config.json`.

**Pregunta abierta:** la política no dice cuándo se aprobó ni cuándo se revisa. Esas dos fechas quedan vacías en la ficha hasta que alguien las dé.

---

# Cada conjunto con su dueño · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-015 · Carteira Crédito Imobiliário: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 3 |
| 2 | El registro de un conjunto en el catálogo pasó la periodicidad de revisión que fija la política (`catalog_review_overdue`) | DS-016 · Biometria Facial Onboarding: su registro en el catálogo se revisó el 2025-11-10 y la política pide revisarlo cada 6 meses | — | Diretoria Digital | 339 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 4 · `00-marco/politica-governanca-dados_2026-09-30.docx` |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-014 · Clientes PF Ativos | Diretoria de Varejo | Confidencial | Cadastro de cliente | sí |
| DS-015 · Carteira Crédito Imobiliário | — | Confidencial | Histórico de transações | sí |
| DS-016 · Biometria Facial Onboarding | Diretoria Digital | Restrita | Cadastro de cliente | sí |
| DS-017 · Logs Autenticação App | Segurança Cibernética | Interna | Logs de acesso digital | sí |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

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

- `00-marco/politica-governanca-dados_2026-09-30.docx`
- `10-catalogo/catalogo_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. No creé una tarea programada porque en una sesión sin nadie presente no hay un sí explícito. Para correrlo a mano: `/criterio-data-governance:governance-wake`.

La corrida quedó registrada como `2026-10-15-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.