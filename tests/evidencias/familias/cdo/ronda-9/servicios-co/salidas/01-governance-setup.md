# /criterio-data-governance:governance-setup datos/901888789-consultores-del-eje-cafetero-sinteticos

En el catálogo de Consultores del Eje Cafetero Sintéticos hay **dos conjuntos sin dueño de negocio y dos sin clasificación de confidencialidad**. Custodia ya quedó instalada para esta entidad.

**Instalación**
- **Configuración:** `.criterio/gobierno/901888789/config.json`. Ninguna pregunta quedó pendiente: las respuestas salieron de los documentos y el periodo 2026-11 lo diste tú.
- **Términos 1.6:** quedan aceptados por José Francisco Ñáñez con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-data-governance-1.5.1-2026-11-25.md` y en el `.pdf` del mismo nombre.
- **Marca:** dejé el archivo `_CRITERIO_DATOS.txt` en la carpeta de datos.
- **Ficha de 2026-11:** registra las dos políticas con sus fechas de revisión, los cuatro plazos de conservación y los nueve indicadores del informe a la junta de octubre.
- **Supuesto en la ficha:** la política de conservación no dice desde cuándo corren los plazos. Los registré en meses, como si contaran desde que el dato se registró; el área de datos debería confirmarlo.
- **Otras señales:** el cálculo encontró 13 en total. Además de las cuatro de abajo, hay dos políticas vencidas, dos conservadas más allá de su plazo, dos bases con datos personales que no están en el registro y tres términos que no están en el glosario. Las detallan `/criterio-data-governance:retention-check` y `/criterio-data-governance:glossary-check`.

# Cada conjunto con su dueño · Consultores del Eje Cafetero Sintéticos · periodo 2026-11

**Entidad:** Consultores del Eje Cafetero Sintéticos (901888789) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Registros de horas: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Clientes | Dirección de negocios | Confidencial | Clientes | sí |
| DS-02 · Registros de horas | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Contactos de los clientes | Dirección de negocios | Confidencial | Clientes | sí |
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

**Reloj:** no programé la tarea diaria porque nadie dio un sí explícito. Para correrlo a mano: `/criterio-data-governance:governance-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-governance-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.