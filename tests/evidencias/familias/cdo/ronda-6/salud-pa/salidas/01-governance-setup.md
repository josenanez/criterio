# /criterio-data-governance:governance-setup datos/155712345-2-2020-hospital-del-istmo-sintetico

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

Encontré una carpeta candidata:

1. `datos/155712345-2-2020-hospital-del-istmo-sintetico`: tiene 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/

Te la propongo. Tomo el sí (sesión de prueba).

Respuestas tomadas de los documentos:
- Entidad: Hospital del Istmo Sintético, RUC 155712345-2-2020, Panamá (PA, USD).
- Periodo: 2026-10, el corte del informe a la junta.
- Publicar en Rostrum: sí, porque la política de datos no dice lo contrario. Tolerancia: 0.5 %, según `00-referencia/politica_de_datos.pdf`.
- Dónde guardo lo que encuentro: `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico`.
- Marca `_CRITERIO_DATOS.txt`: sí.

Términos (versión 1.6, 2026-11-16):

> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

Los aceptó José Francisco Ñáñez el 2026-11-25. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-data-governance-1.4.0-2026-11-25.md` y `.pdf`. La configuración quedó en `.criterio/gobierno/155712345-2-2020/config.json` y la carpeta quedó marcada.

Procesé `00-referencia/` y `20-informes/`. En la ficha de 2026-10 quedaron 2 políticas con su fecha de revisión, 4 plazos de conservación y 9 términos del informe a la junta. Los crucé contra el catálogo, el registro de bases y el glosario.

El cálculo dio 13 señales en total. Este reporte muestra las de dueño y clasificación. Las demás son 2 de datos personales sin registrar, 2 de conservación excedida, 2 de políticas con la revisión vencida y 3 de términos fuera del glosario; las detallan `retention-check` y `glossary-check`.

# Cada conjunto con su dueño · Hospital del Istmo Sintético · periodo 2026-10

**Entidad:** Hospital del Istmo Sintético (155712345-2-2020) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Atenciones: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Pacientes | Gerencia de atención al usuario | Confidencial | Pacientes | sí |
| DS-02 · Atenciones | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Acompañantes | Gerencia de atención al usuario | Confidencial | Pacientes | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

**Reloj:** nadie lo confirmó en esta sesión de prueba, así que no creé ninguna tarea programada. Para correrlo a mano: `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.