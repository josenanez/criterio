# /criterio-resilience:resilience-setup seguridad/9100000001-banco-de-argentina-sintetizado

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**Carpeta:** solo encontré una, `seguridad/9100000001-banco-de-argentina-sintetizado`, así que la tomé como sí. Ya tenía la marca `_CRITERIO_SEGURIDAD.txt` (Banco de Argentina (sintetizado) · 9100000001) y trae las carpetas de `00-referencia/` a `90-continuidad/`.

**Lo que no abro:** aquí no hay nada que dejar fuera. No hay credenciales, llaves ni respaldos.

**Archivos que parecen estar en otra carpeta (no moví nada):**
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `50-escaneos/activos-escaneados_2026-09-30.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-11_revision_2026-08-28.pdf` el motor lo ubicaría en `70-incidentes/`.

**Respuestas tomadas:**
1. **Entidad:** Banco de Argentina (sintetizado), identificación fiscal 9100000001, GT, ARS. Es la que ya había fijado el setup de la familia.
2. **Periodo:** 2026-09.
3. **Plazos de la política** (POL-SEC-02, `00-referencia/politicas-seguridad_2026-09-30.docx`, sección 2):
   - Contención desde la detección: crítica 4 h, alta 8 h, media 24 h, baja 48 h.
   - Revisión posterior desde el cierre: crítica 5, alta 10, media 15 y baja 20 días hábiles.
   - **Falta un dato:** la política no trae la lista de feriados, así que quedó vacía. Si hubo feriados en esas fechas, hay que darlos para que los días hábiles salgan bien.
4. **Matriz de notificaciones** (`matriz-notificaciones_2026-09-30.xlsx`):
   - Incidente crítico: Supervisor Financiero, 4 h.
   - Clientes afectados: CSIRT Sectorial, 4 h.
   - Datos personales: Autoridad de Datos Personales, 2 días hábiles.
   - El motor reconoció todas las columnas.
5. **Calendario de continuidad** (`calendario-continuidad_2026-09-30.xlsx`):
   - Conmutación Sitio Alterno Core (recuperación, DRP): anual.
   - Restauración Base Datos Clientes (restauración de respaldo): semestral.
6. **Estado:** `estado-seguridad/9100000001-banco-de-argentina-sintetizado`.
7. **Términos:**
   > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

   José Francisco Ñáñez los aceptó el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-2.2.0-2026-10-15.md` y en su versión `.pdf`.
8. **Marca:** la carpeta ya estaba marcada, así que no hizo falta otra.

**Configuración:** quedó en `.criterio/resiliencia/9100000001/config.json` y se validó sin problemas.

Procesé 4 documentos de incidentes, 1 revisión y 2 pruebas de continuidad. Las dos pruebas se hicieron en la fecha del calendario. El cálculo también encontró una notificación de la matriz hecha fuera de plazo en INC-2026-11. Este reporte no la muestra; el detalle sale con `/criterio-resilience:notifications`.

# La línea de tiempo de cada incidente · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.2.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-12: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-12_phishing-bloqueado_2026-09-05.pdf` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 8 h · media 24 h · baja 48 h · **Revisión posterior:** critica 5, alta 10, media 15, baja 20 días hábiles

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-2026-11 · Degradación de banca móvil | critica | 2026-08-22T14:00 | 2026-08-22T17:30 | 3.50 | 4.00 | 2026-08-23 | 2026-08-28 |
| INC-2026-12 · Phishing bloqueado | alta | 2026-09-05T09:00 | 2026-09-05T12:30 | 3.50 | 8.00 | 2026-09-06 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-2026-12_phishing-bloqueado_2026-09-05.pdf`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La revisión diaria automática solo se programa si alguien dice que sí, y en esta sesión nadie lo hizo. Para correrlo a mano: `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.