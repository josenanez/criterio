# /criterio-data-governance:catalog-check 

El catálogo tiene 4 conjuntos sin algo que el área de datos debe asignar: 2 sin dueño y 2 sin clasificación. Los términos 1.6 estaban vigentes, y quedó registrada la aceptación de José Francisco Ñáñez con fecha 2026-11-25.

# Cada conjunto con su dueño · Cooperativa de Ahorro Tungurahua Sintética · periodo 2026-11

**Entidad:** Cooperativa de Ahorro Tungurahua Sintética (1790765432001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.2.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-02 · Movimientos: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 3 |
| 2 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-12 · Pagos a proveedores: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_datos.xlsx` fila 7 |
| 3 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-03 · Proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 |
| 4 | Un conjunto no tiene su clasificación de confidencialidad (`dataset_without_classification`) | DS-22 · Contratos con proveedores: el catálogo no trae su clasificación de confidencialidad | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 8 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-01 · Clientes | Gerencia comercial | Confidencial | Clientes | sí |
| DS-02 · Movimientos | — | Restringida | Transaccional | no |
| DS-03 · Proveedores | Compras | — | Proveedores | sí |
| DS-04 · Candidatos | Gestión humana | Confidencial | Candidatos | sí |
| DS-05 · Indicadores de gestión | Planeación | Interna | Transaccional | no |
| DS-12 · Pagos a proveedores | — | Interna | Transaccional | no |
| DS-22 · Contratos con proveedores | Compras | — | Proveedores | no |
| DS-32 · Beneficiarios | Gerencia comercial | Confidencial | Clientes | sí |
| DS-42 · Candidatos a prácticas | Gestión humana | Interna | Candidatos | no |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal y país? → Cooperativa de Ahorro Tungurahua Sintética, 1790765432001, Ecuador (sugerida por los documentos; sesión de prueba, 2026-11-25)
- ¿Periodo? → 2026-11 (sugerido por la fecha de la prueba)
- ¿Se publica en Rostrum? → Sí (la política de datos no dice otra cosa)
- ¿Dónde se guarda lo que encuentro? → estado-datos/1790765432001-cooperativa-de-ahorro-tungurahua-sintetica
- ¿Dejo la marca _CRITERIO_DATOS.txt en la carpeta? → Sí (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-25

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-catalog-check-1`.