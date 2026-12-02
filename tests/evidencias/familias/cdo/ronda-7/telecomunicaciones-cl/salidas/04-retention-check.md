# /criterio-data-governance:retention-check 

Los términos de la versión 1.6 ya estaban vigentes y aceptados, así que no hizo falta registrar la aceptación de nuevo. Corrí el reporte con fecha 2026-11-25 y registré la corrida.

# Las políticas y los plazos · Telecomunicaciones del Biobío Sintéticas · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Custodia, versión 1.4.0 · **Comando:** `retention-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Conserva más de lo que fija la política (`retention_exceeded`) | DS-42 · Candidatos a prácticas: tiene registros desde el 2022-01-01 y la política fija 24 meses para «Candidatos». Todo lo anterior al 2024-11-25 pasó su plazo. | Gestión humana | 1059 | `10-catalogo/catalogo_datos.xlsx` fila 10 · `00-referencia/politica_de_conservacion.pdf` |
| 2 | Conserva más de lo que fija la política (`retention_exceeded`) | DS-04 · Candidatos: tiene registros desde el 2023-06-01 y la política fija 24 meses para «Candidatos». Todo lo anterior al 2024-11-25 pasó su plazo. | Gestión humana | 543 | `10-catalogo/catalogo_datos.xlsx` fila 5 · `00-referencia/politica_de_conservacion.pdf` |
| 3 | Política pasó su fecha de revisión (`policy_review_overdue`) | Política de datos: su revisión tocaba el 2025-06-30 y no hay una versión posterior. | — | 513 | `00-referencia/politica_de_datos.pdf` |
| 4 | Política pasó su fecha de revisión (`policy_review_overdue`) | Política de conservación: su revisión tocaba el 2026-03-01 y no hay una versión posterior. | — | 269 | `00-referencia/politica_de_conservacion.pdf` |

## El resultado

| Política | Aprobada | Revisión | Documento |
|---|---|---|---|
| Política de datos | 2024-06-30 | 2025-06-30 | `00-referencia/politica_de_datos.pdf` |
| Política de conservación | 2025-09-01 | 2026-03-01 | `00-referencia/politica_de_conservacion.pdf` |

| Conjunto | Tipo | Plazo | Registro más antiguo | Lo que vence antes del |
|---|---|---|---|---|
| DS-01 | Suscriptores | 120 meses | 2018-03-01 | 2016-11-25 |
| DS-02 | Transaccional | 120 meses | 2017-01-01 | 2016-11-25 |
| DS-03 | Proveedores | 60 meses | 2023-01-01 | 2021-11-25 |
| DS-04 | Candidatos | 24 meses | 2023-06-01 | 2024-11-25 |
| DS-05 | Transaccional | 120 meses | 2020-01-01 | 2016-11-25 |
| DS-12 | Transaccional | 120 meses | 2024-01-01 | 2016-11-25 |
| DS-22 | Proveedores | 60 meses | 2024-01-01 | 2021-11-25 |
| DS-32 | Suscriptores | 120 meses | 2022-01-01 | 2016-11-25 |
| DS-42 | Candidatos | 24 meses | 2022-01-01 | 2024-11-25 |

Qué se borra o se archiva lo decide el dueño del dato con la política. El reporte solo dice qué pasó su plazo.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Periodo que se evalúa → 2026-11

## Fuentes

- `00-referencia/politica_de_conservacion.pdf`
- `00-referencia/politica_de_datos.pdf`
- `10-catalogo/catalogo_datos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

---

**Registro de la corrida:** `2026-11-25-retention-check-1`. La salida quedó en `estado-datos/76654321-7-telecomunicaciones-del-biobio-sinteticas/corridas/salida-retention-check.md` y el reporte en `gobierno/2026-11/reporte-retention-check.md`.

Copié el reporte del motor como salida de la corrida, sin las líneas de resumen de arriba. El texto que te mostré aquí agrega esas líneas y el cierre del registro, así que el archivo no es idéntico a lo que ves.