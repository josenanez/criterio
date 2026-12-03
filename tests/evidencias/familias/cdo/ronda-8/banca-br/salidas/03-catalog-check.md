# /criterio-data-governance:catalog-check 

Cuatro conjuntos del catálogo necesitan atención: dos sin dueño de negocio y dos sin clasificación de confidencialidad.

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no hizo falta registrar una aceptación nueva.

# Cada conjunto con su dueño · Banco Paulista Sintético · periodo 2026-11

**Entidad:** Banco Paulista Sintético (12345678000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Sin dueño de negocio (`dataset_without_owner`) | DS-02 · Movimentações: el catálogo no le asigna un dueño de negocio | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 3 |
| 2 | Sin dueño de negocio (`dataset_without_owner`) | DS-12 · Pagamentos a fornecedores: el catálogo no le asigna un dueño de negocio | — | `10-catalogo/catalogo-dados-collibra.xlsx` fila 7 |
| 3 | Sin clasificación (`dataset_without_classification`) | DS-03 · Fornecedores: el catálogo no trae su clasificación de confidencialidad | Compras | `10-catalogo/catalogo-dados-collibra.xlsx` fila 4 |
| 4 | Sin clasificación (`dataset_without_classification`) | DS-22 · Contratos com fornecedores: el catálogo no trae su clasificación de confidencialidad | Compras | `10-catalogo/catalogo-dados-collibra.xlsx` fila 8 |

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

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna.

**Fuentes:** `10-catalogo/catalogo-dados-collibra.xlsx` · F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-catalog-check-1`. La salida está en `estado-datos/12345678000190-banco-paulista-sintetico/corridas/salida-catalog-check.md`.

Dos detalles de la corrida:
- Dejé la tabla de señales sin las columnas Monto y Días, que venían vacías. El archivo guardado conserva el reporte completo tal cual.
- El motor informó 17 hallazgos acumulados en la corrida, aunque este reporte solo muestra 4.