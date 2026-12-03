# /criterio-data-governance:catalog-check 

Se revisó el catálogo contra sus dueños y clasificaciones: faltan dos dueños y dos clasificaciones.

# Cada conjunto con su dueño · Consultores del Eje Cafetero Sintéticos · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Custodia 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | `dataset_without_owner` | DS-02 · Registros de horas: sin dueño de negocio | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | `dataset_without_owner` | DS-12 · Pagos a proveedores: sin dueño de negocio | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | `dataset_without_classification` | DS-03 · Proveedores: sin clasificación de confidencialidad | Compras | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | `dataset_without_classification` | DS-22 · Contratos con proveedores: sin clasificación de confidencialidad | Compras | `10-catalogo/catalogo_datos.xlsx` fila 8 |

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

Los términos ya estaban vigentes, así que no registré ninguna aceptación. La corrida quedó registrada como `2026-11-25-catalog-check-1`.