# /criterio-resilience:resilience-setup seguridad/9400000004-banco-de-paraguay-sintetizado

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**Carpeta:** 1. `seguridad/9400000004-banco-de-paraguay-sintetizado`, que tiene de 00-referencia/ a 90-continuidad/. Es la única candidata, así que se toma esa.

**Lo que no abro:** nada. El motor no encontró credenciales, llaves ni respaldos.

**Fuera de su lugar** (es una sugerencia; no muevo nada):
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `50-escaneos/activos-escaneados_2026-09-30.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-41_revision_2026-08-28.pdf` iría en `70-incidentes/`, según el motor.

**Las respuestas, una por línea:**
- **Entidad:** Banco de Paraguay (sintetizado), identificación fiscal 9400000004, PY, PYG.
- **Periodo:** 2026-09.
- **Contención** (POL-SEC-02, sección 2 de `00-referencia/politicas-seguridad_2026-09-30.docx`): crítica 4 h, alta 8 h, media 24 h, baja 48 h.
- **Revisión posterior** (misma sección): crítica 5, alta 10, media 15 y baja 20 días hábiles desde el cierre.
- **Feriados de Paraguay:** ningún documento los trae y nadie los dio, así que `holidays` queda vacío.
- **Matriz de notificaciones** (`00-referencia/matriz-notificaciones_2026-09-30.xlsx`), cuyas columnas reconoce el motor tal como vienen:
  - Supervisor Financiero, si es crítica: 4 h.
  - CSIRT Sectorial, si hay clientes afectados: 4 h.
  - Autoridad de Datos Personales, si hay datos personales: 2 días hábiles. La norma los cuenta «desde la confirmación del compromiso»; el motor los cuenta desde la detección.
- **Calendario** (`00-referencia/calendario-continuidad_2026-09-30.xlsx`):
  - Conmutación Sitio Alterno Core: recuperación, anual, programada para el 2026-08-25.
  - Restauración Base Datos Clientes: restauración, semestral, programada para el 2026-09-18.
- **Estado:** `estado-seguridad/9400000004-banco-de-paraguay-sintetizado`.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé, porque nadie la autorizó en esta sesión.

**Términos:** Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

Los aceptó José Francisco Ñáñez (versión 1.6, 2026-10-15). El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-2.1.0-2026-10-15.md` y `.pdf`.

**Configuración:** `.criterio/resiliencia/9400000004/config.json`, validada sin problemas.

Procesé 2 incidentes, 1 revisión posterior y 2 pruebas de continuidad. El cálculo también marcó una notificación de la matriz hecha fuera de plazo; el detalle lo da `/criterio-resilience:notifications`. Los días hábiles se cuentan sin feriados de Paraguay.

# La línea de tiempo de cada incidente · Banco de Paraguay (sintetizado) · periodo 2026-09

**Entidad:** Banco de Paraguay (sintetizado) (9400000004) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-42: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-42_phishing-bloqueado_2026-09-05.pdf, p. 1 (horas en -04:00)` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 8 h · media 24 h · baja 48 h · **Revisión posterior:** critica 5, alta 10, media 15, baja 20 días hábiles

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-2026-41 · Degradación de banca móvil | critica | 2026-08-22T14:00 | 2026-08-22T17:30 | 3,50 | 4,00 | 2026-08-23 | 2026-08-28 |
| INC-2026-42 · Phishing bloqueado | alta | 2026-09-05T09:00 | 2026-09-05T12:30 | 3,50 | 8,00 | 2026-09-06 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-2026-42_phishing-bloqueado_2026-09-05.pdf, p. 1 (horas en -04:00)`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. En esta sesión de prueba nadie confirmó una tarea programada; a mano se corre con `/criterio-resilience:resilience-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La corrida quedó registrada como `2026-10-15-resilience-setup-1`, con su salida en `estado-seguridad/9400000004-banco-de-paraguay-sintetizado/corridas/salida-resilience-setup.md`.