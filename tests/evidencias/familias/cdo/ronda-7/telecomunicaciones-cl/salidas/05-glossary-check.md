# /criterio-data-governance:glossary-check 

Los términos vigentes ya estaban aceptados (versión 1.6), así que no hizo falta registrar una aceptación nueva. El reporte compara los términos de los informes con el glosario y los conjuntos con datos personales con el registro de la organización.

# El glosario y el registro · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Entidad:** Telecomunicaciones del Biobío Sintéticas (76654321-7) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `glossary-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-03 · Proveedores: el catálogo dice que tiene datos personales y no está en el registro | — | Compras | — | `10-catalogo/catalogo_datos.xlsx` fila 4 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 2 | Un conjunto con datos personales no está en el registro de bases de datos personales de la organización (`personal_data_unregistered`) | DS-32 · Líneas adicionales: el catálogo dice que tiene datos personales y no está en el registro | — | Gerencia comercial | — | `10-catalogo/catalogo_datos.xlsx` fila 9 · `10-catalogo/registro_de_bases_personales.xlsx` |
| 3 | Un término de un informe de dirección no tiene su definición en el glosario de negocio (`term_not_in_glossary`) | «Costo de adquisición»: el informe lo usa y el glosario no lo define | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 4 | Ídem (`term_not_in_glossary`) | «Índice de abandono de suscriptores» | — | — | — | `20-informes/informe_junta_2026-10.pdf` |
| 5 | Ídem (`term_not_in_glossary`) | «Margen operacional» | — | — | — | `20-informes/informe_junta_2026-10.pdf` |

## El resultado

| Término | En el glosario |
|---|---|
| Cartera vencida, Líneas activas, Ingresos por servicios, Recargas, Equipos financiados, Índice de satisfacción | sí |
| Margen operacional, Costo de adquisición, Índice de abandono de suscriptores | no |

| Conjunto con datos personales | En el registro de bases |
|---|---|
| DS-01 · Suscriptores, DS-04 · Candidatos | sí |
| DS-03 · Proveedores, DS-32 · Líneas adicionales | no |

Lo que exige la ley de cada país sobre el registro de bases de datos personales lo confirma el área. Aquí solo se compara el catálogo con el registro de la organización.

**Lo que no se pudo procesar:** todo lo que llegó se procesó.
**Preguntas que hizo:** periodo que se evalúa → 2026-11.

**Fuentes:** `10-catalogo/catalogo_datos.xlsx`, `10-catalogo/registro_de_bases_personales.xlsx`, `20-informes/informe_junta_2026-10.pdf`, F-01.

La corrida quedó registrada como `2026-11-25-glossary-check-1`. La salida completa está en `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/corridas/salida-glossary-check.md`.