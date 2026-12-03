# /criterio-resilience:resilience-setup seguridad/901999123-operador-de-fibra-del-pacifico-sintetico

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**Carpeta:** encontré una sola, `seguridad/901999123-operador-de-fibra-del-pacifico-sintetico`. Ya tenía la marca `_CRITERIO_SEGURIDAD.txt` (Operador de Fibra del Pacífico Sintético · NIT 901999123) y las carpetas de la 00 a la 90. La tomé como respuesta, porque es una sesión de prueba, y no volví a pedir la marca.

**No abro:**
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

**Sugerencia sobre la estructura:** el inventario indica que `80-revisiones/INC-OFP-10{1,2,3}_revision.md` deberían estar en `70-incidentes/`. Las procesé como revisiones posteriores, en la carpeta donde están, y no moví nada.

**Respuestas que tomé de los documentos:**
- **Entidad:** Operador de Fibra del Pacífico Sintético, NIT 901999123, Colombia. Es la misma que ya había fijado el setup de Alexis.
- **Periodo:** 2026-10.
- **Contención** (política de respuesta a incidentes, sección 5): crítica 4 h, alta 12 h, media 48 h, baja 120 h.
- **Revisión posterior** (sección 7): 10 días calendario después del cierre.
- **Matriz de notificaciones:**
  - Comisión de Regulación de Comunicaciones: incidentes críticos, 24 h.
  - Autoridad de protección de datos: incidentes con datos personales, 72 h.
  - Clientes afectados: 72 h.
  - Comité de riesgos: todos los incidentes, 48 h.
  - Reconocí todas las columnas sin ajustar nada.
- **Calendario de continuidad:** 5 pruebas, cada una con su tipo y su frecuencia en días.
- **Estado:** `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico`.
- **Términos (versión 1.6):** «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal». Los aceptó José Francisco Ñáñez el 2026-10-15.

**Configuración:** `.criterio/resiliencia/901999123/config.json`, validada sin problemas.

**Comprobante de aceptación:** `.criterio/terminos/aceptacion-criterio-resilience-2.0.1-2026-10-15.md` y su `.pdf`.

Procesé 6 incidentes con sus constancias, 3 revisiones posteriores y 4 informes de prueba. El motor encontró 8 señales; aquí van las de la línea de tiempo de los incidentes. Las de notificaciones y de pruebas de continuidad salen con `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

# La línea de tiempo de cada incidente · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OFP-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 18 horas y la política da 12 | — | — | — | `70-incidentes/INC-OFP-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OFP-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 12 horas | — | — | — | `70-incidentes/INC-OFP-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-OFP-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 10 días | — | — | 41 | `70-incidentes/INC-OFP-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 12 h · media 48 h · baja 120 h · **Revisión posterior:** 10 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-OFP-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 120,00 | 2026-08-25 | — |
| INC-OFP-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-OFP-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T08:00 | 18,00 | 12,00 | 2026-09-15 | 2026-09-20 |
| INC-OFP-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-OFP-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 12,00 | — | — |
| INC-OFP-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 48,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-OFP-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-OFP-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-OFP-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada solo se crea con un sí explícito, y en esta sesión de prueba nadie lo dio. A mano se corre con `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`, con 8 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.