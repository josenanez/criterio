# /criterio-resilience:resilience-setup seguridad/9500000005-banco-de-honduras-sintetizado

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario. No notifico a nadie.

**Carpeta:** la única candidata es `seguridad/9500000005-banco-de-honduras-sintetizado`, que tiene de `00-referencia/` a `90-continuidad/`, y trabajé sobre ella.
**Excluidos:** ninguno. La carpeta no trae credenciales, llaves ni respaldos.
**Fuera de lugar:** solo lo sugiero, no moví nada.
- Los dos `50-escaneos/activos-escaneados_*.csv` irían en `00-referencia/`.
- El motor sugiere llevar `80-revisiones/INC-2026-51_revision_2026-08-28.pdf` a `70-incidentes/`.

**Lo que registré** (sesión de prueba, con las respuestas que trae la instrucción y las que proponen los documentos):
- **Entidad:** Banco de Honduras (sintetizado), identificación fiscal 9500000005 (sintética), HN, en HNL. Periodo 2026-09, fecha de corte 2026-10-15.
- **Plazos de contención:** crítica 4 h, alta 8 h, media 24 h, baja 48 h. Salen de la política de respuesta a incidentes (POL-SEC-02, sección 2 de `politicas-seguridad_2026-09-30.docx`).
- **Revisión posterior:** crítica 5, alta 10, media 15 y baja 20 días hábiles desde el cierre, de la misma sección.
- **Matriz de notificaciones:** el motor la reconoció tal cual, sin mapear columnas.
  - Supervisor Financiero: incidentes críticos, 4 h.
  - CSIRT Sectorial: con clientes afectados, 4 h.
  - Autoridad de Datos Personales: con datos personales, 2 días hábiles.
- **Calendario de continuidad:**
  - Conmutación Sitio Alterno Core: recuperación, anual.
  - Restauración Base Datos Clientes: restauración, semestral.
- **Estado:** `estado-seguridad/9500000005-banco-de-honduras-sintetizado`.
- **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.1.0-2026-10-15.md` y en el `.pdf` del mismo nombre.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** nadie respondió, así que no la dejé.
- **Configuración:** `.criterio/resiliencia/9500000005/config.json`, validada y sin problemas.

**Dos cosas quedan para una persona:**
- **Feriados:** los de Honduras no están en los documentos. Los días hábiles se contaron quitando solo los fines de semana.
- **Matriz y normativa no coinciden:** la matriz pide notificar al Supervisor solo en incidentes críticos y al CSIRT solo si hay clientes afectados. La Circular CNBS N° 018/2022, art. 21, pide notificar a los dos en cualquiera de esos casos. Apliqué la matriz tal cual.

El cómputo también encontró una notificación tardía, que detalla `/criterio-resilience:notifications`. Las pruebas de continuidad se ven con `/criterio-resilience:continuity-tests`.

---

# La línea de tiempo de cada incidente · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.1.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-2026-52: cerrado el 2026-09-06 y sin revisión posterior; la política da 10 días hábiles | — | — | 27 | `70-incidentes/INC-2026-52_phishing-bloqueado_2026-09-05.pdf, p. 1` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 8 h · media 24 h · baja 48 h · **Revisión posterior:** critica 5, alta 10, media 15, baja 20 días hábiles

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-2026-51 · Degradación de la banca móvil | critica | 2026-08-22T14:00 | 2026-08-22T17:30 | 3.50 | 4.00 | 2026-08-23 | 2026-08-28 |
| INC-2026-52 · Phishing bloqueado | alta | 2026-09-05T09:00 | 2026-09-05T12:30 | 3.50 | 8.00 | 2026-09-06 | — |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal y su país? → Banco de Honduras (sintetizado), 9500000005 (sintética), HN, HNL
- ¿Qué periodo? → 2026-09, el trimestre cerrado
- ¿Registro los plazos de contención 4/8/24/48 horas y de revisión 5/10/15/20 días hábiles de POL-SEC-02? → Sí, tomados de 00-referencia/politicas-seguridad_2026-09-30.docx, sección 2 (POL-SEC-02)
- ¿Registro la matriz de notificaciones tal como está en 00-referencia/matriz-notificaciones_2026-09-30.xlsx? → Sí
- ¿Registro el calendario de continuidad de 00-referencia/calendario-continuidad_2026-09-30.xlsx? → Sí
- ¿Dónde guardo el estado? → estado-seguridad/9500000005-banco-de-honduras-sintetizado
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sin respuesta en esta sesión de prueba; no se marcó
- Los feriados de Honduras no están en los documentos; ¿cuáles aplican al conteo de días hábiles? → Sin respuesta en esta sesión; se contaron solo los fines de semana
- La matriz separa Supervisor Financiero (crítica) y CSIRT Sectorial (clientes afectados); la Circular CNBS N° 018/2022, art. 21 pide a ambos en cualquiera de los dos casos. ¿Cuál manda? → Sin respuesta en esta sesión; se aplicó la matriz tal cual

## Fuentes

- `70-incidentes/INC-2026-52_phishing-bloqueado_2026-09-05.pdf, p. 1`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj, porque en esta sesión de prueba nadie confirmó la tarea programada. A mano se corre con `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`, y la salida completa en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/corridas/salida-resilience-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.