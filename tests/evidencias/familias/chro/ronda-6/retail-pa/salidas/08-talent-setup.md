# /criterio-talent:talent-setup talento/15565432122012-almacenes-del-istmo-sinteticos

Cándido quedó instalado para **Almacenes del Istmo Sintéticos (15565432122012, Panamá)**. Ya tiene la ficha de noviembre de 2026 con los 10 candidatos y el primer reporte de vacantes. Como en esta prueba nadie respondía, tomé las respuestas de los documentos.

**Carpeta:** `talento/15565432122012-almacenes-del-istmo-sinteticos`. Es la única candidata y ya estaba marcada con `_CRITERIO_TALENTO.txt`, así que no pregunté por la marca.

**Columnas:** el motor reconoció todas las del registro de vacantes, el de autorizaciones, la exportación del ATS (que viene en inglés: Candidate ID, Requisition ID, Applied Date, Stage, Last Activity) y la base interna. No hubo que agregar nada a `columns`.

**Respuestas:**
- **Entidad y periodo:** las mismas del setup de Norma; periodo 2026-11.
- **Plazo para cubrir una vacante:** 30 días. La política dice: «Una vacante se cubre en un máximo de 30 días calendario desde su apertura» (`00-referencia/politica-de-seleccion.pdf`, Plazos).
- **Días que se guardan los datos de un candidato:** 120. La política dice: «Los datos de un candidato que no quedó en el cargo se conservan 120 días desde que termina su proceso».
- **Estándar:** O*NET (`00-referencia/onet-31-0-sintetico`).
- **¿Publicar en Rostrum?** No.
- **Dónde guardo lo que encuentro:** `estado-talento/15565432122012-almacenes-del-istmo-sinteticos`.

**Términos (v1.6):** los mostré tal cual y quedaron aceptados a nombre de José Francisco Ñáñez, con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.1.0-2026-11-16.md` y en `.pdf`.

**Configuración:** `.criterio/seleccion/15565432122012/config.json`.

**La ficha:** procesé las hojas de vida y sus soportes de los 10 candidatos. Las fotografías de CAN-702 y CAN-706 no se abrieron, y la fecha de nacimiento que trae la hoja de vida de CAN-706 tampoco se copió: la ficha guarda solo qué tipo de dato es y dónde está. El motor encontró **13 señales** en total. Este reporte muestra solo las de vacantes; las demás salen con `/criterio-talent:cv-check` y `/criterio-talent:privacy-check`.

# Las vacantes contra su plazo · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.1.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-71 · PT-01: abierta desde el 2026-09-15; la política da 30 días y el plazo venció el 2026-10-15 | — | Itzel Pinzón | 32 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-74 · PT-04: abierta desde el 2026-10-01; la política da 30 días y el plazo venció el 2026-10-31 | — | Itzel Pinzón | 16 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-71 | PT-01 | 2026-09-15 | 30 días | 2026-10-15 | — | 62 | Itzel Pinzón |
| VAC-72 | PT-03 | 2026-10-25 | 30 días | 2026-11-24 | — | 22 | Itzel Pinzón |
| VAC-73 | PT-02 | 2026-03-01 | 30 días | 2026-03-31 | 2026-04-10 | 40 | Itzel Pinzón |
| VAC-74 | PT-04 | 2026-10-01 | 30 días | 2026-10-31 | — | 46 | Itzel Pinzón |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

**Revisión diaria:** la tarea programada solo se crea con un sí explícito, y aquí nadie lo dio, así que no la creé. Para correrlo a mano: `/criterio-talent:talent-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.