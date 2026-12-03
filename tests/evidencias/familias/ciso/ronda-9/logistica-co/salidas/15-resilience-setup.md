# /criterio-resilience:resilience-setup seguridad/901999456-operador-logistico-del-caribe-sintetico

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**Carpeta:** solo hay una candidata, y ya tiene la marca `_CRITERIO_SEGURIDAD.txt`:
1. `seguridad/901999456-operador-logistico-del-caribe-sintetico`: marcada como Operador Logístico del Caribe Sintético (NIT 901999456). Tiene todas las carpetas, de `00-referencia/` a `90-continuidad/`.

Respuesta sugerida: esa, así que sigo con ella. Como ya está marcada, no hace falta marcarla otra vez.

**Lo que no abro** (credenciales, llaves y respaldos):
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un archivo .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un archivo .zip es una llave, una credencial o un respaldo.

**Estructura:** las tres revisiones `80-revisiones/INC-OLC-101…103_revision.md` irían en `70-incidentes/`. Es solo una sugerencia; no muevo nada.

**Respuestas tomadas de los documentos y de la configuración que ya dejaron Alexis y Guillermo:**
- **Entidad:** Operador Logístico del Caribe Sintético, NIT 901999456, Colombia (CO), igual que en la configuración de Alexis.
- **Periodo:** 2026-10.
- **Plazos de contención** (`00-referencia/politica-respuesta-incidentes.docx`, sección 5): crítica 6 h, alta 24 h, media 72 h y baja 168 h.
- **Revisión posterior** (sección 7): 15 días calendario después del cierre.
- **Matriz de notificaciones** (`00-referencia/matriz-notificaciones.csv`): reconocí todas las columnas.

  | Destinatario | Cuándo aplica | Plazo |
  |---|---|---|
  | Superintendencia de Transporte | crítica | 24 h |
  | Autoridad de protección de datos | datos personales | 72 h |
  | Clientes afectados | clientes afectados | 72 h |
  | Comité de riesgos | todos | 48 h |

- **Calendario de continuidad** (`00-referencia/calendario-continuidad.xlsx`):

  | Prueba | Tipo | Frecuencia |
  |---|---|---|
  | Plan de continuidad del negocio | continuidad | cada 365 días |
  | Recuperación del centro de datos alterno | recuperación | cada 180 días |
  | Restauración del sistema de gestión de bodegas | restauración | cada 90 días |
  | Restauración del correo corporativo | restauración | cada 90 días |
  | Restauración de la base de clientes | restauración | cada 180 días |

- **Dónde guardo lo que encuentro:** `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico`, el mismo que usan los demás agentes.

**Términos:** aquí están, tal cual:
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

José Francisco Ñáñez los aceptó el 2026-10-15 (términos 1.6, versión 2.0.1). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-2.0.1-2026-10-15.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó en `.criterio/resiliencia/901999456/config.json`, y la validación no encontró problemas.

**Primera ficha:** procesé 6 incidentes, 9 constancias de notificación, 3 revisiones posteriores y 4 informes de pruebas de continuidad. El motor encontró 8 señales:
- 2 incidentes contenidos fuera de plazo
- 1 incidente sin revisión posterior
- 2 notificaciones tardías
- 1 prueba de continuidad vencida
- 2 pruebas de restauración vencidas

El reporte de abajo solo trae la línea de tiempo de los incidentes. Las notificaciones y las pruebas tienen sus propios reportes: `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

# La línea de tiempo de cada incidente · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OLC-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-OLC-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OLC-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-OLC-106_informe.docx, línea de tiempo (contención: pendiente; cierre: abierto)` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-OLC-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-OLC-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 6 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-OLC-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-OLC-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T14:40 | 5,50 | 6,00 | 2026-09-08 | 2026-09-12 |
| INC-OLC-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-OLC-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T13:00 | 5,50 | 6,00 | 2026-09-26 | 2026-09-30 |
| INC-OLC-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-OLC-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-OLC-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-OLC-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-OLC-106_informe.docx, línea de tiempo (contención: pendiente; cierre: abierto)`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito, y en esta sesión de prueba nadie lo dio. Para correrlo a mano: `/criterio-resilience:resilience-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.