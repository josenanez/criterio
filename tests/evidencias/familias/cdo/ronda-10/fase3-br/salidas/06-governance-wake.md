# /criterio-data-governance:governance-wake 

Hoy (2026-10-15) tocaba `governance-scan` por la revisión semanal. No había peticiones abiertas y los términos están vigentes. No llegó ningún documento nuevo ni cambió ninguno. La ficha de 2026-09 ya tenía todo registrado, así que no hubo nada que agregarle. El reporte trae 9 señales.

El inventario encontró 9 archivos guardados en carpetas que no son las de la estructura esperada (`00-marco`, `30-linhagem`, `40-qualidade`). No los moví: la decisión es del área de datos.

# Qué cambió en el gobierno · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `governance-scan`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `personal_data_unregistered` | DS-017 · Logs Autenticação App: el catálogo dice que tiene datos personales y no está en el registro de las operaciones de tratamiento de la organización | Segurança Cibernética | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `10-catalogo/ropa_2026-09-30.xlsx` |
| 2 | `processing_without_legal_basis` | OP-08 · Prevenção à fraude biométrica: el registro de operaciones de tratamiento no le asigna una base legal | — | — | `10-catalogo/ropa_2026-09-30.xlsx` fila 3 |
| 3 | `retention_exceeded` | DS-017 · Logs Autenticação App: conserva registros desde el 2024-05-01, y la política fija 12 meses para «Logs de acesso digital»: todo lo anterior al 2025-10-15 pasó su plazo | Segurança Cibernética | 532 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 5 · `00-marco/conservacao_2026-09-30.xlsx` fila 4 |
| 4 | `dataset_without_owner` | DS-015 · Carteira Crédito Imobiliário: el catálogo no le asigna un dueño de negocio | — | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 3 |
| 5 | `processing_review_overdue` | OP-09 · Relatórios regulatórios BACEN: la operación se revisó el 2025-06-30 y la política pide revisar el registro cada 12 meses | — | 472 | `10-catalogo/ropa_2026-09-30.xlsx` fila 4 · `00-marco/politica-governanca-dados_2026-09-30.docx` |
| 6 | `catalog_review_overdue` | DS-016 · Biometria Facial Onboarding: su registro en el catálogo se revisó el 2025-11-10 y la política pide revisarlo cada 6 meses | Diretoria Digital | 339 | `10-catalogo/catalogo_2026-09-30.xlsx` fila 4 · `00-marco/politica-governanca-dados_2026-09-30.docx` |
| 7–9 | `term_not_in_glossary` | «Provisão para Devedores Duvidosos», «Saldo Carteira Crédito Imobiliário» y «Total de Clientes PF Ativos»: el informe los usa y el glosario de negocio no los define | — | — | `20-informes/balancete_2026-09-30.xlsx` |

## El resultado

**Conjuntos en el catálogo:** 4 · **Con datos personales:** 4 · **Políticas en la ficha:** 1 · **Términos de los informes:** 3.

## Lo que no se pudo procesar

- `00-marco/politica-governanca-dados_2026-09-30.docx`: la ficha no trae la fecha de revisión de la Política Corporativa de Governança e Qualidade de Dados (Brasil).

## Las preguntas que hizo

- La política no dice su fecha de aprobación ni la de su próxima revisión: ¿cuáles son? → No hubo respuesta en esta sesión, así que quedan vacías en la ficha.
- Las preguntas de la configuración (entidad, periodo 2026-09, publicar en Rostrum: sí, carpeta de estado, marca `_CRITERIO_DATOS.txt`: sí) quedaron con las respuestas que ya tenían.

## Fuentes

`00-marco/conservacao_2026-09-30.xlsx` · `00-marco/politica-governanca-dados_2026-09-30.docx` · `10-catalogo/catalogo_2026-09-30.xlsx` · `10-catalogo/ropa_2026-09-30.xlsx` · `20-informes/balancete_2026-09-30.xlsx` · F-01 (`families/criterio-cdo/FUENTES.es.md`)

---

Las dos corridas quedaron registradas con el caso 2026-09: `2026-10-15-governance-scan-2` y `2026-10-15-governance-wake-1`.

En la salida guardada del wake van, tal cual y enteros, las dos líneas de arriba y el reporte que escribió el motor. La tabla que aparece aquí está abreviada: junté las tres señales de glosario en una fila y quité la columna Monto, que venía vacía.