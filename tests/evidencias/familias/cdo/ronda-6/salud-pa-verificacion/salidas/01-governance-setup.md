# /criterio-data-governance:governance-setup datos/155712345-2-2020-hospital-del-istmo-sintetico

Custodia quedó lista para el Hospital del Istmo Sintético y la primera revisión del catálogo encontró 4 pendientes: dos conjuntos sin dueño y dos sin clasificación de confidencialidad.

**Respuestas tomadas** (sesión de prueba, cada una es la sugerida):
- **Carpeta:** `datos/155712345-2-2020-hospital-del-istmo-sintetico`, la única candidata. Tiene 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/.
- **Entidad:** Hospital del Istmo Sintético, RUC 155712345-2-2020, Panamá (PA).
- **Moneda:** puse USD por el país; ningún documento la dice.
- **Periodo:** 2026-11.
- **Publicar en Rostrum:** sí. Es la opción por omisión y la política de datos no dice otra cosa.
- **Dónde guardo el estado:** `estado-datos/155712345-2-2020-hospital-del-istmo-sintetico`.
- **Tolerancia entre una cifra y su fuente:** 0.5 %, como dice la política de datos.
- **Marca `_CRITERIO_DATOS.txt`:** sí, ya está en la carpeta.
- **Términos v1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.4.0-2026-11-25.md` y su `.pdf`.

La configuración quedó en `.criterio/gobierno/155712345-2-2020/config.json`. A la ficha del periodo 2026-11 llevé 2 políticas, 4 plazos de conservación y 9 términos del informe a la junta. El periodo tiene 13 señales en total. Las que no son del catálogo (conservación, revisión de políticas, términos fuera del glosario y bases personales sin registro) se ven con `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Hospital del Istmo Sintético · periodo 2026-11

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

**Cuándo vuelvo:** sin reloj. La tarea programada pide un sí explícito y en esta sesión nadie lo dio. Para correrla a mano: `/criterio-data-governance:governance-wake`.

La corrida quedó registrada como `2026-11-25-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.