# /criterio-data-governance:governance-setup datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

Encontré una sola carpeta candidata:

1. `datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica`: tiene 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/

La tomo (respuesta sugerida: sí). Inventario: 11 documentos, ninguno fuera de lugar y ninguno ilegible.

Esto es lo que tomé de los documentos para cada pregunta:
- **Entidad:** Autoridad de Trámites del Istmo Sintética, identificación fiscal 155799876-2-2022, país PA. Moneda USD, la que circula en Panamá; los documentos no la dicen.
- **Periodo:** 2026-11, como lo dio la persona.
- **Publicar en Rostrum:** sí, porque la política de datos no dice otra cosa.
- **Dónde guardo lo que encuentro:** `estado-datos/155799876-2-2022-autoridad-de-tramites-del-istmo-sintetica`.
- **Diferencia que se tolera entre una cifra y su fuente:** 0.5 %, según la política de datos (`00-referencia/politica_de_datos.pdf`, p. 1).
- **Marca `_CRITERIO_DATOS.txt`:** no la dejé, porque nadie la autorizó en esta sesión.

**Términos (versión 1.6, del 2026-11-16):**

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-data-governance-1.4.0-2026-11-25.md` y en el `.pdf` del mismo nombre.

La configuración quedó en `.criterio/gobierno/155799876-2-2022/config.json`.

Procesé las dos políticas, el plazo de conservación de cada tipo de dato y los términos del informe de junta, y los llevé a la ficha de 2026-11. El catálogo tiene conjuntos sin dueño y sin clasificación; decidir quién responde y cómo se clasifican le toca al área de datos.

# Cada conjunto con su dueño · Autoridad de Trámites del Istmo Sintética · periodo 2026-11

**Entidad:** Autoridad de Trámites del Istmo Sintética (155799876-2-2022) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Trámites: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Ciudadanos | Dirección de atención ciudadana | Confidencial | Ciudadanos | sí |
| DS-02 · Trámites | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Beneficiarios | Dirección de atención ciudadana | Confidencial | Ciudadanos | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

**Reloj:** no creé la tarea programada, porque nadie respondió en esta sesión. Se corre a mano con `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.