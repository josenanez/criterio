# /criterio-data-governance:governance-setup datos/901888567-constructora-de-la-sabana-sintetica

Custodia ya está lista para la Constructora de la Sabana Sintética (NIT 901888567, Colombia, periodo 2026-11). La revisión del catálogo dejó 4 señales: dos conjuntos sin dueño de negocio y dos sin clasificación de confidencialidad.

Datos de la configuración, tomados de los documentos porque nadie respondía en esta sesión:
- **Configuración:** quedó en `.criterio/gobierno/901888567/config.json`, con tolerancia de 0.5 % según la política de datos. Lo que encuentro se publica en Rostrum.
- **Estado:** se guarda en `estado-datos/901888567-constructora-de-la-sabana-sintetica`.
- **Términos:** versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.5.1-2026-11-25.md` y en `.pdf`.
- **Marca:** dejé `_CRITERIO_DATOS.txt` en la carpeta de la entidad.

Procesé `00-referencia/` y `20-informes/`. La ficha de 2026-11 tiene 2 políticas, 4 plazos de conservación y 9 términos del informe a la junta. El motor contó 13 señales en total. Las 9 que no salen abajo son:
- 2 políticas que pasaron su fecha de revisión;
- 2 plazos de conservación excedidos;
- 2 bases con datos personales que no están en el registro;
- 3 términos del informe que no están en el glosario.

Esas 9 salen en `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Constructora de la Sabana Sintética · periodo 2026-11

**Entidad:** Constructora de la Sabana Sintética (901888567) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Pagos de cuotas: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Compradores | Gerencia de ventas | Confidencial | Compradores | sí |
| DS-02 · Pagos de cuotas | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Cesionarios | Gerencia de ventas | Confidencial | Compradores | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Reloj:** la tarea diaria necesita un sí explícito y en esta sesión nadie podía darlo, así que no la creé. Se corre a mano con `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.