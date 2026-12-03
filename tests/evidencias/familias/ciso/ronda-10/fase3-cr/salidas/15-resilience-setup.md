# /criterio-resilience:resilience-setup seguridad/9300000003-banco-de-costa-rica-sintetizado

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

Amparo quedó instalada sobre el Banco de Costa Rica (sintetizado), con la configuración validada y sin problemas. La primera ficha, del periodo 2026-09, da dos señales.

**La carpeta:** había una sola candidata, `seguridad/9300000003-banco-de-costa-rica-sintetizado`, y ya tenía la marca `_CRITERIO_SEGURIDAD.txt`. La tomé y no la volví a marcar.

**Lo que no abro:** no había credenciales, llaves ni respaldos, así que no excluí nada.

**Archivos que el motor ve fuera de su lugar** (es solo una sugerencia; no moví nada):
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `…_2026-09-30.csv` irían en `00-referencia/`.
- Para `80-revisiones/INC-2026-31_revision_2026-08-28.pdf` el motor sugiere `70-incidentes/`.

**Las respuestas**, una por línea, sacadas de los documentos o de lo que dijo la persona:
1. **Entidad:** Banco de Costa Rica (sintetizado), identificación 9300000003 (sintética), CR, CRC.
2. **Periodo:** 2026-09.
3. **Plazos de contención** (POL-SEC-02, `politicas-seguridad_2026-09-30.docx`, sección 2): crítica 4 h, alta 8 h, media 24 h, baja 48 h.
4. **Revisión posterior** (misma sección), contada desde el cierre en días hábiles: crítica 5, alta 10, media 15, baja 20.
5. **Feriados de Costa Rica:** ningún documento los da y nadie respondió. Dejé `holidays` vacío, así que los días hábiles cuentan de lunes a viernes. Conviene completarlos.
6. **Matriz de notificaciones:**
   - Supervisor Financiero: si el incidente es crítico, en 4 h.
   - CSIRT Sectorial: si hay clientes afectados, en 4 h.
   - Autoridad de Datos Personales: si hay datos personales, en 2 días hábiles.
   - El motor reconoció todas las columnas.
7. **Calendario de continuidad:**
   - Conmutación Sitio Alterno Core: recuperación, anual.
   - Restauración Base Datos Clientes: restauración, semestral.
8. **Estado:** `estado-seguridad/9300000003-banco-de-costa-rica-sintetizado`.
9. **Términos 1.6:** mostré el texto completo y quedaron aceptados por José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.1.0-2026-10-15.md` y `.pdf`.

**La configuración** está en `.criterio/resiliencia/9300000003/config.json`.

**La primera ficha:** procesé 2 incidentes con 2 constancias de notificación, 1 revisión posterior y 2 pruebas de continuidad. El reporte trae una de las dos señales. La otra es una notificación hecha tarde, que no aparece en este reporte y se ve con `/criterio-resilience:notifications`.

# La línea de tiempo de cada incidente · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-32: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-32_phishing-bloqueado_2026-09-05.pdf, p. 1` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 8 h · media 24 h · baja 48 h · **Revisión posterior:** critica 5, alta 10, media 15, baja 20 días hábiles

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-2026-31 · Degradación de la banca móvil | critica | 2026-08-22T14:00 | 2026-08-22T17:30 | 3,50 | 4,00 | 2026-08-23 | 2026-08-28 |
| INC-2026-32 · Phishing bloqueado | alta | 2026-09-05T09:00 | 2026-09-05T12:30 | 3,50 | 8,00 | 2026-09-06 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal, país y moneda? → Banco de Costa Rica (sintetizado), 9300000003 (sintética), CR, CRC — dados por la persona
- ¿Periodo? → 2026-09, el trimestre cerrado — dado por la persona
- ¿Plazos de contención y de revisión posterior? → Los de POL-SEC-02: contención crítica 4 h, alta 8 h, media 24 h, baja 48 h; revisión crítica 5, alta 10, media 15, baja 20 días hábiles desde el cierre
- ¿Qué feriados de Costa Rica cuentan para los días hábiles? → Sin respuesta en esta sesión: holidays queda vacío y los días hábiles cuentan de lunes a viernes
- ¿Dónde se guarda el estado? → estado-seguridad/9300000003-banco-de-costa-rica-sintetizado — dado por la persona

## Fuentes

- `70-incidentes/INC-2026-32_phishing-bloqueado_2026-09-05.pdf, p. 1`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**El reloj:** pregunté si quieres que Amparo revise sola, los días hábiles a las 7:00, lo que toca. Nadie respondió y la tarea solo se crea con un sí explícito, así que quedó **sin reloj**. Para correrlo a mano: `/criterio-resilience:resilience-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.