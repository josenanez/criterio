# /criterio-data-governance:governance-setup datos/155790123-2-2018-operador-logistico-de-colon-sintetico

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

Encontré una sola carpeta candidata:

1. `datos/155790123-2-2018-operador-logistico-de-colon-sintetico`: tiene 00-referencia/, 10-catalogo/, 20-informes/, 30-calidad/.

Propuesta: esa carpeta. Tomo el sí y sigo. Tiene 11 documentos, cada uno en su lugar.

- **Entidad:** Operador Logístico de Colón Sintético, RUC 155790123-2-2018, Panamá (PA), según la carpeta y sus documentos. **Moneda:** USD; los documentos no la dicen, así que es una sugerencia.
- **Periodo:** 2026-11.
- **Publicar en Rostrum:** sí; la política de datos no dice otra cosa.
- **Estado:** `estado-datos/155790123-2-2018-operador-logistico-de-colon-sintetico`.
- **Tolerancia entre una cifra y su fuente:** 0.5 %, según la política de datos.
- **Términos (versión 1.6):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  Los aceptó José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.5.1-2026-11-25.md` y `.pdf`.
- **Marca `_CRITERIO_DATOS.txt`:** sí, quedó en la carpeta de la entidad.

La configuración está en `.criterio/gobierno/155790123-2-2018/config.json`. En la ficha de 2026-11 quedaron 2 políticas, 4 plazos de conservación y 9 términos del informe a la junta. El cálculo encontró 13 señales en total. Este reporte muestra las del catálogo; las de políticas, plazos, glosario y registro de bases las muestran `retention-check` y `glossary-check`.

# Cada conjunto con su dueño · Operador Logístico de Colón Sintético · periodo 2026-11

**Entidad:** Operador Logístico de Colón Sintético (155790123-2-2018) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Envíos: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Clientes | Gerencia comercial de carga | Confidencial | Clientes | sí |
| DS-02 · Envíos | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Destinatarios | Gerencia comercial de carga | Confidencial | Clientes | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué periodo se evalúa? → 2026-11
- ¿Moneda de la entidad? → USD (sugerida: Panamá; los documentos no la dicen)

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Reloj:** en esta sesión de prueba nadie dio un sí explícito, así que no creé la tarea programada. A mano se corre con `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.