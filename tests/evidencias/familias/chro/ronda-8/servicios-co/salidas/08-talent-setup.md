# /criterio-talent:talent-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Cándido quedó listo sobre Consultores Asociados del Café Sintéticos (NIT 901777654) y dejó la primera ficha de 2026-11: 11 candidatos y 15 señales. Dos vacantes siguen abiertas después de su plazo.

Como nadie respondía, tomé cada respuesta de los documentos o de la configuración que ya dejó Norma:

| Pregunta | Respuesta tomada | De dónde sale |
|---|---|---|
| Carpeta | `talento/901777654-consultores-asociados-del-cafe-sinteticos` | Era la única que encontré |
| Entidad y país | Consultores Asociados del Café Sintéticos · NIT 901777654 · CO | Configuración de Norma |
| Periodo | 2026-11 | Fecha de la prueba |
| Plazo para cubrir una vacante | 45 días | `politica-de-seleccion.pdf`, «Plazos» |
| Días que se conservan los datos | 180 | Misma fuente |
| Lo que un perfil no puede pedir | Edad, sexo, estado civil, fotografía | Misma fuente, «Lo que no se pide» |
| Estándar de ocupaciones | CUOC | Configuración de Norma |
| Publicar los reportes de candidatos en Rostrum | No | Respuesta propuesta |
| Dónde guardo lo que encuentro | `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos` | Configuración de Norma |
| Marca `_CRITERIO_TALENTO.txt` | Sí, ya está en la carpeta | Respuesta propuesta |

- **Tablas:** reconocí las columnas del registro de vacantes, el de autorizaciones, la exportación del ATS y la base interna, así que no hubo que registrar ninguna en `columns`.
- **Configuración:** está en `.criterio/seleccion/901777654/config.json`.
- **Términos:** registré la aceptación de José Francisco Ñáñez (versión 1.6, 2026-11-16). El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.4.0-2026-11-16.md` y `.pdf`.
- **Datos que no se tratan:** CAN-A02 y CAN-A06 traen una fotografía, y la hoja de vida de CAN-A06 trae la fecha de nacimiento. En la ficha quedó solo de qué tipo es cada dato y dónde está, sin su valor, y el motor no los usa.
- **Las 15 señales, por tipo:**
  - 3 requisitos sin evidencia
  - 3 casos de datos que no se tratan
  - 2 vacantes vencidas
  - 2 sin autorización de datos
  - 2 afirmaciones sin soporte
  - 1 certificación vencida
  - 1 empleo con fechas que no coinciden
  - 1 caso que pasó el tiempo de conservación

  Solo las de vacantes salen en el reporte de abajo.

# Las vacantes contra su plazo · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `vacancy-status`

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

**Cuándo vuelvo:** sin reloj. Crear la tarea diaria necesita un sí explícito y en esta prueba nadie lo dio; a mano se corre con `/criterio-talent:talent-wake`.

Guardé lo que se mostró en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-setup.md` y la corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.