# /criterio-data-governance:glossary-check 

Los términos vigentes ya estaban aceptados (versión 1.6), así que no hizo falta registrarlos de nuevo. Este es el reporte del periodo 2026-11, tal cual lo escribió el motor.

# El glosario y el registro · Constructora de la Sabana Sintética · periodo 2026-11

**Entidad:** Constructora de la Sabana Sintética (901888567) · **Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Conjunto con datos personales que no está en el registro de bases (`personal_data_unregistered`) | DS-03 · Proveedores | Compras | `10-catalogo/catalogo_datos.xlsx` fila 4 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 2 | Conjunto con datos personales que no está en el registro de bases (`personal_data_unregistered`) | DS-32 · Cesionarios | Gerencia de ventas | `10-catalogo/catalogo_datos.xlsx` fila 9 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 3 | Término de un informe de dirección sin definición en el glosario (`term_not_in_glossary`) | «Costo por unidad vendida» | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Término de un informe de dirección sin definición en el glosario (`term_not_in_glossary`) | «Índice de rotación del inventario de unidades» | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Término de un informe de dirección sin definición en el glosario (`term_not_in_glossary`) | «Margen de obra» | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

| Término | En el glosario |
|---|---|
| Cuotas vencidas | sí |
| Compradores activos | sí |
| Ventas escrituradas | sí |
| Margen de obra | **no** |
| Recaudo de cuotas iniciales | sí |
| Avance de obra facturado | sí |
| Costo por unidad vendida | **no** |
| Índice de satisfacción | sí |
| Índice de rotación del inventario de unidades | **no** |

Todos los términos salen de `20-informes/informe_junta_2026-10.pdf`.

| Conjunto con datos personales | En el registro de bases |
|---|---|
| DS-01 · Compradores | sí |
| DS-03 · Proveedores | **no** |
| DS-04 · Candidatos | sí |
| DS-32 · Cesionarios | **no** |

Lo que exige la ley de cada país sobre el registro de bases de datos personales y sobre las bases legales lo confirma el área. Aquí solo se compara el catálogo con el registro de la organización.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `10-catalogo/catalogo_datos.xlsx`
- `10-catalogo/registro_de_bases_personales.xlsx`
- `20-informes/informe_junta_2026-10.pdf`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-glossary-check-1`. Lo mostrado está en `corridas/salida-glossary-check.md`, dentro de la carpeta de estado de la entidad.