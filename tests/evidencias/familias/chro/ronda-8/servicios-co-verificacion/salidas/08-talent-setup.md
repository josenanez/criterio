# /criterio-talent:talent-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Soy Cándido. Pongo cada afirmación de una hoja de vida al lado de su soporte y cada candidato al lado del perfil; no doy puntajes ni decido sobre nadie.

**Carpeta:** 1. `talento/901777654-consultores-asociados-del-cafe-sinteticos`. Tiene la marca `_CRITERIO_TALENTO.txt` (Consultores Asociados del Café Sintéticos · NIT 901777654) y las carpetas 00-referencia/ a 50-ats/. Es la única que encontré, así que trabajé con ella.

**Lo que reconocí:**
- **Registro de vacantes:** Vacante, Perfil, Apertura, Cierre, Estado, Plazo días, Responsable.
- **Registro de autorizaciones:** candidato, fecha, finalidad.
- **Exportación del ATS:** Candidate ID, Requisition ID, Applied Date, Stage, Last Activity.
- **Base interna:** persona, ocupacion, cargo, area.

Reconocí todas las columnas, así que no hubo que nombrar ninguna a mano. No abrí las dos fotografías (`CAN-A02/foto.jpg` y `CAN-A06/foto.jpg`): la ficha anota solo de qué tipo son y dónde están.

**Respuestas tomadas de los documentos:**
- **Entidad:** Consultores Asociados del Café Sintéticos · NIT 901777654 · Colombia, la misma que ya fijó Norma.
- **Periodo:** 2026-11.
- **Plazo para cubrir una vacante:** 45 días. La política de selección (`00-referencia/politica-de-seleccion.pdf`) dice: «Una vacante se cubre en un máximo de 45 días calendario desde su apertura, salvo que el registro de vacantes fije otro plazo.»
- **Conservación de los datos:** 180 días. La misma política dice: «Los datos de un candidato que no quedó en el cargo se conservan 180 días desde que termina su proceso».
- **Lo que no se puede pedir:** edad, sexo, estado civil y fotografía, según la misma política.
- **Estándar de ocupaciones:** el de la CUOC del DANE, el mismo que usa Norma.
- **Publicar los reportes de candidatos en Rostrum:** no.
- **Dónde guardo lo que encuentro:** `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos`.
- **Marca de la carpeta:** ya la tenía, así que no hizo falta preguntarlo.

**Términos:**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-11-16 (versión 1.6 de los términos). El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.4.0-2026-11-16.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó en `.criterio/seleccion/901777654/config.json` y pasó la validación sin problemas.

**La primera ficha:** de los 39 archivos de `30-candidatos/` procesé 37, de 11 candidatos; los otros 2 son las fotografías. Todo quedó en `estado-talento/…/seleccion/2026-11/ficha.json`. El motor encontró 15 señales en total:

| Señal | Cuántas |
|---|---|
| Vacantes abiertas después de su plazo | 2 |
| Candidatos sin autorización de tratamiento de datos | 2 |
| Datos que ya pasaron el tiempo de conservación | 1 |
| Certificación vencida | 1 |
| Afirmaciones de la hoja de vida sin soporte | 2 |
| Empleo con fechas distintas en la hoja de vida y en el certificado | 1 |
| Datos que llegaron y no se deben tratar | 3 |
| Requisitos del perfil sin evidencia | 3 |

Las señales de candidatos las detallan `/criterio-talent:cv-check` y `/criterio-talent:privacy-check`.

---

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

---

**Cuándo vuelvo:** sin reloj. Nadie confirmó la tarea programada en esta sesión de prueba; para correrlo a mano: `/criterio-talent:talent-wake`.

La salida quedó en `estado-talento/…/corridas/salida-talent-setup.md` y la corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.