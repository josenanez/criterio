# /criterio-data-governance:retention-check 

Los términos de esta versión ya estaban aceptados (vigentes). Por eso no registré una aceptación nueva a nombre de José Francisco Ñáñez.

# Las políticas y los plazos · Petrolera del Magdalena Medio Sintética · periodo 2026-11

**Entidad:** Petrolera del Magdalena Medio Sintética (900555377) · **Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Conserva registros más tiempo del que fija la política | DS-42 · Candidatos a prácticas: registros desde 2022-01-01; la política fija 24 meses para «Candidatos», así que todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 1059 | `10-catalogo/catalogo_datos.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 2 | Conserva registros más tiempo del que fija la política | DS-04 · Candidatos: registros desde 2023-06-01; mismo plazo de 24 meses, todo lo anterior al 2024-11-25 pasó su plazo | Gestión humana | 543 | `10-catalogo/catalogo_datos.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 3 | Política pasó su fecha de revisión | Política de datos: la revisión tocaba el 2025-06-30 y no hay versión posterior | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 4 | Política pasó su fecha de revisión | Política de conservación: la revisión tocaba el 2026-03-01 y no hay versión posterior | — | 269 | `00-referencia/politica_de_conservacion.pdf` |

Qué se borra o se archiva lo decide el dueño del dato con la política. Aquí solo se dice qué pasó su plazo.

El reporte completo está en `estado-datos/900555377-petrolera-del-magdalena-medio-sintetica/gobierno/2026-11/reporte-retention-check.md`. Ahí está la tabla con los 9 conjuntos y su plazo. Todo lo que llegó se procesó.

- **Pregunta del reporte:** el periodo se tomó como 2026-11, sin intervención.
- **Corrida registrada:** `2026-11-25-retention-check-1`. La salida mostrada quedó en `corridas/salida-retention-check.md`.
- **Hallazgos:** el motor reporta 13 en total. Son los 4 de arriba más otros que el motor cuenta en esta corrida pero que este reporte no detalla.