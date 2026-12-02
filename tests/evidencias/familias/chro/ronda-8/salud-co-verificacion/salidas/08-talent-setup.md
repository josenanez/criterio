# /criterio-talent:talent-setup talento/900888321-clinica-altos-del-valle-sintetica

Cándido quedó configurado para la Clínica Altos del Valle Sintética (NIT 900888321) y ya corrió la primera ficha: el reporte marca **dos vacantes abiertas después del plazo de la política**.

**Lo que respondí con lo que traen los documentos, una línea cada una:**
- **Carpeta:** `talento/900888321-clinica-altos-del-valle-sintetica`. Era la única candidata y ya estaba marcada, así que no se volvió a marcar.
- **Entidad:** Clínica Altos del Valle Sintética · NIT 900888321 · CO.
- **Periodo:** 2026-11.
- **Plazo de cobertura:** 30 días. La política dice: «Una vacante se cubre en un máximo de 30 días calendario desde su apertura, salvo que el registro de vacantes fije otro plazo» (`00-referencia/politica-de-seleccion.pdf`).
- **Conservación de datos:** 180 días. La misma política dice: «Los datos de un candidato que no quedó en el cargo se conservan 180 días desde que termina su proceso».
- **Lo que un perfil no puede pedir:** edad, sexo, estado civil y fotografía, según la misma política.
- **Estándar:** CUOC, el mismo que usa Norma.
- **Publicar candidatos en Rostrum:** no.
- **Dónde guardo lo que encuentro:** `estado-talento/900888321-clinica-altos-del-valle-sintetica`.

**Registros:** el motor validó el de vacantes, el de autorizaciones, la exportación del ATS (con cabeceras en inglés) y la base interna. No hubo que registrar ninguna columna en `columns`.

**Términos 1.6:** José Francisco Ñáñez los aceptó el 2026-11-16. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-talent-1.4.0-2026-11-16.md` y `.pdf`.

**Configuración:** `.criterio/seleccion/900888321/config.json`.

**Primera ficha:** procesé 9 hojas de vida con sus soportes, 37 documentos en total. Dos imágenes, `CAN-902/foto.jpg` y `CAN-906/foto.jpg`, no tienen nombre de soporte: las tomé como fotografías, no las abrí y la ficha solo registra que llegaron y dónde están. `compute` encontró 15 señales en total.

---

# Las vacantes contra su plazo · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-91 · PS-01: abierta desde el 2026-08-01; la política da 30 días y el plazo venció el 2026-08-31 | — | Marcela Ospina | 77 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-94 · PS-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Julián Restrepo | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-91 | PS-01 | 2026-08-01 | 30 días | 2026-08-31 | — | 107 | Marcela Ospina |
| VAC-92 | PS-04 | 2026-10-25 | 30 días | 2026-11-24 | — | 22 | Marcela Ospina |
| VAC-93 | PS-03 | 2026-02-01 | 30 días | 2026-03-03 | 2026-03-10 | 37 | Julián Restrepo |
| VAC-94 | PS-07 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | Julián Restrepo |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de talento de la entidad? → Sí: talento/900888321-clinica-altos-del-valle-sintetica (única candidata, ya marcada).
- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, CO (marca de la carpeta y configuración de Norma).
- ¿Periodo? → 2026-11.
- ¿Plazo de cobertura de una vacante? → 30 días calendario desde la apertura, salvo plazo propio en el registro (00-referencia/politica-de-seleccion.pdf, Plazos).
- ¿Días de conservación de los datos de un candidato? → 180 días desde que termina su proceso (00-referencia/politica-de-seleccion.pdf, Plazos).
- ¿Estándar? → CUOC, el mismo de Norma: 00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx.
- ¿Se publican los reportes de candidatos en Rostrum? → No.
- ¿Dónde se guarda el estado? → estado-talento/900888321-clinica-altos-del-valle-sintetica.
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-16.
- ¿Se deja la marca _CRITERIO_TALENTO.txt? → Ya estaba marcada; no se vuelve a marcar.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

---

**Cuándo vuelvo:** sin reloj. La tarea programada pide un sí explícito y en esta sesión de prueba nadie lo dio. Para correrlo a mano: `/criterio-talent:talent-wake`.

La corrida quedó registrada como `2026-11-16-talent-setup-1`, y lo que mostré está en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.