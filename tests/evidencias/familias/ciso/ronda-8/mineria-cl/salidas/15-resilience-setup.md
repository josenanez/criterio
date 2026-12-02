# /criterio-resilience:resilience-setup seguridad/766123458-minera-del-desierto-de-atacama-sintetica

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**La carpeta:** solo hay una candidata, `seguridad/766123458-minera-del-desierto-de-atacama-sintetica`. Ya tenía el archivo `_CRITERIO_SEGURIDAD.txt` con el nombre Minera del Desierto de Atacama (sintética), 766123458, y trae las subcarpetas de `00-referencia/` a `90-continuidad/`. Trabajé sobre esa.

**Lo que no abro:**
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: los .pem son llaves, credenciales o respaldos.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: los .zip son llaves, credenciales o respaldos.

**Sobre la estructura de la carpeta:** el motor sugiere mover las tres revisiones de `80-revisiones/` a `70-incidentes/`. No moví nada y las procesé donde están.

**Respuestas que tomé de los documentos (una por pregunta):**
- **Entidad:** Minera del Desierto de Atacama (sintética), 766123458, Chile, en pesos chilenos. Es la misma que ya había fijado el setup de Alexis.
- **Periodo:** 2026-10.
- **Plazos de contención:** crítica 4 h, alta 24 h, media 72 h y baja 168 h. Salen de la sección 5 de `politica-respuesta-incidentes.docx`.
- **Revisión posterior:** 15 días calendario después del cierre, según la sección 7 de la misma política.
- **Matriz de notificaciones:** viene de `matriz-notificaciones.csv`:
  - Servicio Nacional de Geología y Minería, en incidentes críticos, 24 h.
  - Autoridad de protección de datos, cuando hay datos personales, 72 h.
  - Clientes afectados, cuando los hay, 72 h.
  - Comité de riesgos, en todos los incidentes, 48 h.
- **Calendario de continuidad:** cinco pruebas en `calendario-continuidad.xlsx`:
  - Plan de continuidad del negocio, cada 365 días.
  - Recuperación del centro de datos alterno, cada 180 días.
  - Restauración del sistema de control de la planta concentradora, cada 90 días.
  - Restauración del correo corporativo, cada 90 días.
  - Restauración de la base de clientes, cada 180 días.
- **Dónde guardo lo que encuentro:** en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica`, la misma carpeta que usa Alexis.
- **Términos, versión 1.6:** los acepta José Francisco Ñáñez con fecha 2026-10-15. Este es el texto: «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal»
- **Marca de la carpeta:** sí. Ya estaba puesta y quedó renovada.

**La configuración** quedó en `.criterio/resiliencia/766123458/config.json` y pasó la validación sin problemas. **El comprobante de aceptación** está en `.criterio/terminos/aceptacion-criterio-resilience-1.8.0-2026-10-15.md` y en el `.pdf` del mismo nombre.

Procesé 6 incidentes con sus 9 constancias de notificación, 3 revisiones posteriores y 4 pruebas de continuidad. El motor encontró además notificaciones hechas tarde y pruebas vencidas; las detallan `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

# La línea de tiempo de cada incidente · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-MDC-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-MDC-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-MDC-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-MDC-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-MDC-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-MDC-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-MDC-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-MDC-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-MDC-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-MDC-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-MDC-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-MDC-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-MDC-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-MDC-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-MDC-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no hay nadie que lo dé, así que no la creé. Para correrlo a mano: `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`, y lo que se mostró está guardado en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-resilience-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.