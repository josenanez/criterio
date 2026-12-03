# /criterio-data-governance:glossary-check 

Los términos están vigentes (versión 1.6), así que no hizo falta aceptarlos de nuevo. Corrí el reporte con fecha 2026-11-25.

# El glosario y el registro · Consultores del Eje Cafetero Sintéticos · periodo 2026-11

**Entidad:** Consultores del Eje Cafetero Sintéticos (901888789) · **Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.5.1 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | `personal_data_unregistered` | DS-03 · Proveedores: el catálogo dice que tiene datos personales y no está en el registro de bases de datos personales | Compras | `10-catalogo/catalogo_datos.xlsx` fila 4 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 2 | `personal_data_unregistered` | DS-32 · Contactos de los clientes: el catálogo dice que tiene datos personales y no está en el registro | Dirección de negocios | `10-catalogo/catalogo_datos.xlsx` fila 9 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 3 | `term_not_in_glossary` | «Costo por propuesta ganada»: el informe lo usa y el glosario no lo define | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | `term_not_in_glossary` | «Índice de rotación de consultores»: el informe lo usa y el glosario no lo define | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | `term_not_in_glossary` | «Margen de proyectos»: el informe lo usa y el glosario no lo define | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

| Término | En el glosario |
|---|---|
| Cartera vencida de clientes | sí |
| Clientes con proyectos | sí |
| Honorarios netos | sí |
| Margen de proyectos | **no** |
| Anticipos | sí |
| Horas facturables | sí |
| Costo por propuesta ganada | **no** |
| Índice de satisfacción | sí |
| Índice de rotación de consultores | **no** |

Todos los términos salen de `20-informes/informe_junta_2026-10.pdf`.

| Conjunto con datos personales | En el registro de bases |
|---|---|
| DS-01 · Clientes | sí |
| DS-03 · Proveedores | **no** |
| DS-04 · Candidatos | sí |
| DS-32 · Contactos de los clientes | **no** |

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

---

**Corrida registrada:** `2026-11-25-glossary-check-1`. La salida quedó en `estado-datos/901888789-consultores-del-eje-cafetero-sinteticos/corridas/salida-glossary-check.md`.

Hay dos cosas sobre cómo hice el registro:
- **Salida guardada:** es una copia del reporte que escribió el motor. No incluye estas líneas de introducción ni de cierre.
- **Aceptación:** no registré ninguna, porque los términos ya estaban aceptados desde la versión 1.5.1. El nombre que se me dio para registrarla no se usó.