# /criterio-data-governance:governance-setup datos/12345678000190-banco-paulista-sintetico

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

**Carpeta:** hay una sola candidata: `datos/12345678000190-banco-paulista-sintetico`, que tiene `00-referencia/`, `10-catalogo/`, `20-informes/` y `30-calidad/`. Tomé la respuesta sugerida: sí, esa.

**Inventario:** encontré 10 documentos nuevos: 3 en `00-referencia/`, 2 en `10-catalogo/`, 1 en `20-informes/` y 4 en `30-calidad/`. Ninguno está fuera de lugar ni es ilegible, y la carpeta sigue la estructura recomendada.

**Preguntas, con la respuesta que tomé:**
1. **Entidad:** Banco Paulista Sintético, CNPJ 12345678000190, Brasil (BRL). Sale de la carpeta y de la política de dados.
2. **Periodo:** 2026-11, el que dio la persona.
3. **¿Publico lo que encuentro en Rostrum?** Sí; la política de dados no dice otra cosa.
4. **Dónde guardo lo que encuentro:** en `estado-datos/12345678000190-banco-paulista-sintetico`, fuera de los documentos.
5. **Términos** (versión 1.6, del 2026-11-16):

   > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

   Los aceptó José Francisco Ñáñez el 2026-11-25.
6. **¿Marco la carpeta con `_CRITERIO_DATOS.txt`?** Sí, la respuesta sugerida.

**Listo:**
- La configuración quedó en `.criterio/gobierno/12345678000190/config.json`.
- La marca quedó en la carpeta de la entidad.
- El comprobante de aceptación quedó en `.criterio/terminos/aceptacion-criterio-data-governance-1.5.1-2026-11-25.md` y `.pdf`.

**Ficha 2026-11:** procesé `00-referencia/` y `20-informes/`. Registré 2 políticas con su fecha de revisión, 4 plazos de conservación y 9 términos del informe de junta. El cálculo del periodo dejó 17 señales:
- 2 conjuntos sin dueño
- 2 conjuntos sin clasificación
- 2 políticas con la revisión vencida
- 2 plazos de conservación excedidos
- 2 conjuntos con datos personales que no están en el registro de operaciones
- 2 operaciones sin base legal
- 2 operaciones sin plazo de conservación
- 3 términos que no están en el glosario

Las de dueño y clasificación son las de este reporte. Las demás las detallan `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Movimentações: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagamentos a fornecedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Fornecedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos com fornecedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Clientes | Diretoria comercial | Confidencial | Clientes | sí |
| DS-02 · Movimentações | — | Restrita | Transacional | no |
| DS-03 · Fornecedores | Compras | — | Fornecedores | sí |
| DS-04 · Candidatos | Gestão de pessoas | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestão | Planejamento | Interna | Transacional | no |
| DS-12 · Pagamentos a fornecedores | — | Interna | Transacional | no |
| DS-22 · Contratos com fornecedores | Compras | — | Fornecedores | no |
| DS-32 · Beneficiários | Diretoria comercial | Confidencial | Clientes | sí |
| DS-42 · Candidatos a estágio | Gestão de pessoas | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo-dados-collibra.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea diaria solo se crea con un sí explícito, y en esta sesión de prueba nadie lo dio. Para correrlo a mano: `/criterio-data-governance:governance-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.