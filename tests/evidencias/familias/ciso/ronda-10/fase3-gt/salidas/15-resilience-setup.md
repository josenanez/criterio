# /criterio-resilience:resilience-setup seguridad/9200000002-banco-de-guatemala-sintetizado

Amparo ya está configurada para el Banco de Guatemala (sintetizado) y la primera ficha (2026-09) da 2 señales. Más abajo va el reporte tal como lo escribió el motor. Esa señal es la de INC-2026-22, que no tiene revisión posterior. La otra es una notificación tarde de INC-2026-21; el reporte de abajo no la detalla y la muestra `/criterio-resilience:notifications`.

**Carpeta:** 1. `seguridad/9200000002-banco-de-guatemala-sintetizado`. Ya tenía la marca `_CRITERIO_SEGURIDAD.txt` y las diez carpetas. Respuesta sugerida: sí. No la volví a marcar.

**Excluidos:** ninguno. La carpeta no trae credenciales, llaves ni respaldos.

**Fuera de lugar (solo sugerencia, no moví nada):** los dos `50-escaneos/activos-escaneados_*.csv` irían en `00-referencia/`, y `80-revisiones/INC-2026-21_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Respuestas (tomé la sugerida en cada una):**
- **Entidad:** Banco de Guatemala (sintetizado), 9200000002, GT, GTQ. Periodo 2026-09. El estado queda en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado`.
- **Plazos de la política** (POL-SEC-02, sección 2 de `politicas-seguridad_2026-09-30.docx`):
  - Contención: crítica 4 h, alta 8 h, media 24 h, baja 48 h.
  - Revisión posterior: 5, 10, 15 y 20 días hábiles desde el cierre, en el mismo orden.
- **Matriz de notificaciones:** Supervisor Financiero si es crítica, 4 h. CSIRT Sectorial si hay clientes afectados, 4 h. Autoridad de Datos Personales si hay datos personales, 2 días hábiles. El motor reconoce las columnas tal como vienen.
- **Calendario de continuidad:** Conmutación Sitio Alterno Core, anual. Restauración Base Datos Clientes, semestral.
- **Feriados de Guatemala:** ningún documento los trae y no los inventé. Por ahora solo se descuentan fines de semana; quedó como pregunta en la ficha.
- **Rostrum:** la configuración de Amparo no tiene un ajuste para publicar, así que no agregué uno.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-2.1.0-2026-10-15.md` y `.pdf`.
- **Configuración:** `.criterio/resiliencia/9200000002/config.json`, validada sin problemas.

Procesé 2 incidentes, 1 revisión posterior y 2 pruebas, y todo lo llevé a la ficha.

# La línea de tiempo de cada incidente · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-22: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-22_phishing-bloqueado_2026-09-05.pdf` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 8 h · media 24 h · baja 48 h · **Revisión posterior:** critica 5, alta 10, media 15, baja 20 días hábiles

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-2026-21 · Degradación de banca móvil | critica | 2026-08-22T14:00 | 2026-08-22T17:30 | 3.50 | 4.00 | 2026-08-23 | 2026-08-28 |
| INC-2026-22 · Phishing bloqueado | alta | 2026-09-05T09:00 | 2026-09-05T12:30 | 3.50 | 8.00 | 2026-09-06 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Qué plazos de contención y de revisión posterior aplican? → Los de POL-SEC-02, sección 2 de 00-referencia/politicas-seguridad_2026-09-30.docx: contención 4/8/24/48 horas y revisión 5/10/15/20 días hábiles (crítica/alta/media/baja).
- ¿Qué feriados de Guatemala se descuentan de los días hábiles? → Ni la política ni la normativa los traen; no se dieron. Solo se descuentan fines de semana.

## Fuentes

- `70-incidentes/INC-2026-22_phishing-bloqueado_2026-09-05.pdf`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** no hay tarea programada. Crearla necesita un sí explícito y en esta sesión nadie lo dio. A mano se corre con `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.