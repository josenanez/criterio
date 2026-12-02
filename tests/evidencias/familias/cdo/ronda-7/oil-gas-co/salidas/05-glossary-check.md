# /criterio-data-governance:glossary-check 

Los términos están vigentes (versión 1.6, aceptados antes con la 1.4.0), así que no hizo falta registrar una aceptación nueva. El motor escribió el reporte del periodo 2026-11 en `estado-datos/900555377-petrolera-del-magdalena-medio-sintetica/gobierno/2026-11/reporte-glossary-check.md`.

# El glosario y el registro · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Cita |
|---|---|---|---|---|
| 1 | Conjunto con datos personales fuera del registro de bases (`personal_data_unregistered`) | DS-03 · Proveedores: el catálogo dice que tiene datos personales y no está en el registro de la organización | Compras | `10-catalogo/catalogo_datos.xlsx` fila 4 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 2 | Conjunto con datos personales fuera del registro de bases (`personal_data_unregistered`) | DS-32 · Comunidades del área de influencia: el catálogo dice que tiene datos personales y no está en el registro de la organización | Gerencia de comercialización de crudo | `10-catalogo/catalogo_datos.xlsx` fila 9 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 3 | Término sin definición en el glosario (`term_not_in_glossary`) | «Costo de levantamiento por barril» | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Término sin definición en el glosario (`term_not_in_glossary`) | «Índice de producción diferida» | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Término sin definición en el glosario (`term_not_in_glossary`) | «Margen operacional» | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

Seis de los nueve términos del informe de junta están en el glosario. Faltan los tres de arriba.

De los cuatro conjuntos con datos personales, DS-01 · Compradores y DS-04 · Candidatos están en el registro. DS-03 y DS-32 no.

Lo que exige la ley de cada país sobre el registro lo confirma el área. Aquí solo se compara el catálogo con el registro de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué periodo se evalúa? → 2026-11. Como nadie podía responder, tomé el periodo de la fecha de prueba.

## Fuentes

- `10-catalogo/catalogo_datos.xlsx`
- `10-catalogo/registro_de_bases_personales.xlsx`
- `20-informes/informe_junta_2026-10.pdf`

La corrida quedó registrada como `2026-11-25-glossary-check-1`, con 13 hallazgos. La salida completa está en `estado-datos/900555377-petrolera-del-magdalena-medio-sintetica/corridas/salida-glossary-check.md`.