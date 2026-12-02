# /criterio-data-governance:governance-setup datos/900555377-petrolera-del-magdalena-medio-sintetica

Soy Custodia. Pongo cada dato del catálogo al lado de quien responde por él, de su clasificación y de su plazo; no asigno dueños ni borro nada.

Custodia quedó instalada en la Petrolera del Magdalena Medio Sintética. El catálogo tiene dos conjuntos sin dueño y dos sin clasificación de confidencialidad.

**Carpeta:** solo encontré una candidata, `datos/900555377-petrolera-del-magdalena-medio-sintetica`, y la tomé. Tiene las carpetas 00-referencia/, 10-catalogo/, 20-informes/ y 30-calidad/. Procesé sus 11 documentos; ninguno estaba fuera de lugar ni se pudo dejar de procesar.

**Lo que fijé desde los documentos y la respuesta que diste:**
- **Entidad:** Petrolera del Magdalena Medio Sintética, NIT 900555377, Colombia.
- **Periodo:** 2026-11, como indicaste.
- **Publicar en Rostrum:** sí, porque la política de datos no dice lo contrario.
- **Dónde guardo lo que encuentro:** `estado-datos/900555377-petrolera-del-magdalena-medio-sintetica`.
- **Diferencia tolerada entre una cifra y su fuente:** 0,5 %, según la política de datos.
- **Términos:** se mostraron tal cual. José Francisco Ñáñez los aceptó el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.4.0-2026-11-25.md` y en el `.pdf` del mismo nombre.
- **Marca `_CRITERIO_DATOS.txt`:** quedó en la carpeta de la entidad.

**Configuración:** `.criterio/gobierno/900555377/config.json`.

**Ficha del periodo:** tiene 2 políticas, 4 plazos de conservación y 9 términos del informe de junta de octubre.

El cálculo del periodo encontró 13 señales: 2 conjuntos sin dueño, 2 sin clasificación, 2 políticas con la revisión vencida, 2 plazos de conservación superados, 3 términos que no están en el glosario y 2 bases con datos personales sin registrar. El reporte de abajo muestra solo las del catálogo. Las demás aparecen en `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Despachos: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Compradores | Gerencia de comercialización de crudo | Confidencial | Compradores | sí |
| DS-02 · Despachos | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Comunidades del área de influencia | Gerencia de comercialización de crudo | Confidencial | Compradores | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué periodo se evalúa? → 2026-11

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Revisión diaria automática:** no la creé, porque en una sesión sin nadie presente no hubo un sí explícito. Para correrla a mano: `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-governance-setup-1`, con la salida en `estado-datos/900555377-petrolera-del-magdalena-medio-sintetica/corridas/salida-governance-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.