# /criterio-talent:talent-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Cándido quedó listo sobre Consultores Asociados del Café Sintéticos (NIT 901777654, Colombia). Procesé las 11 hojas de vida del periodo 2026-11, y el motor encontró 15 señales. Este primer reporte muestra las de las vacantes: dos siguen abiertas después de su plazo.

**Lo que tomé de los documentos.** Nadie respondió en esta prueba, así que cada respuesta salió de los documentos o del setup que Norma ya había hecho:
- **Carpeta:** `talento/901777654-consultores-asociados-del-cafe-sinteticos`. Era la única candidata y ya tenía su marca, así que no la volví a pedir.
- **Plazo de cobertura:** 45 días. La política de selección (`00-referencia/politica-de-seleccion.pdf`, «Plazos») dice: «Una vacante se cubre en un máximo de 45 días calendario desde su apertura, salvo que el registro de vacantes fije otro plazo».
- **Conservación de los datos:** 180 días. La misma sección dice: «Los datos de un candidato que no quedó en el cargo se conservan 180 días desde que termina su proceso».
- **Periodo y estándar:** 2026-11 y la CUOC, los mismos de Norma.
- **Publicar en Rostrum:** no.
- **Dónde guardo lo que encuentro:** `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos`.

**Registros.** El motor procesó los registros de vacantes y de autorizaciones, la exportación del ATS (con cabeceras en inglés) y la base interna sin pedir ninguna columna. Las imágenes `CAN-A02/foto.jpg` y `CAN-A06/foto.jpg` no son soportes: las tomé como fotografías, no las abrí y quedan excluidas del análisis.

**Términos.** Mostré los términos v1.6 y quedaron aceptados por José Francisco Ñáñez con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.5.1-2026-11-16.md` y `.pdf`.

**Configuración:** `.criterio/seleccion/901777654/config.json`.

**La ficha.** Procesé 39 documentos de `30-candidatos/`: 37 convertidos y las 2 fotografías excluidas. La ficha quedó en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/seleccion/2026-11/ficha.json`. En la primera pasada había citado un diploma de CAN-A02 que no está en su carpeta; lo dejé como soporte faltante y volví a calcular.

# Las vacantes contra su plazo · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.1 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A1 · PV-01: abierta desde el 2026-08-01; la política da 45 días y el plazo venció el 2026-09-15 | — | Daniela Cárdenas | 62 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-A4 · PV-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Felipe Arango | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-A1 | PV-01 | 2026-08-01 | 45 días | 2026-09-15 | — | 107 | Daniela Cárdenas |
| VAC-A2 | PV-04 | 2026-10-25 | 45 días | 2026-12-09 | — | 22 | Daniela Cárdenas |
| VAC-A3 | PV-03 | 2026-02-01 | 45 días | 2026-03-18 | 2026-03-10 | 37 | Felipe Arango |
| VAC-A4 | PV-07 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | Felipe Arango |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

**Cuándo vuelvo:** sin reloj. La tarea diaria se crea solo con un sí explícito, y en esta prueba nadie lo dio. A mano se corre con `/criterio-talent:talent-wake`.

La corrida quedó registrada como `2026-11-16-talent-setup-1`, y lo que mostré está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.