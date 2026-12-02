# /criterio-resilience:resilience-setup seguridad/900555812-operadora-de-campos-del-llano-sintetica

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

Amparo quedó configurada para la Operadora de Campos del Llano Sintética (NIT 900555812, Colombia), con periodo 2026-10. Como en esta sesión nadie podía contestar, tomé cada respuesta de los documentos.

**Carpeta.** Había una sola candidata y ya tenía la marca `_CRITERIO_SEGURIDAD.txt`: `seguridad/900555812-operadora-de-campos-del-llano-sintetica`. No la volví a marcar.

**Lo que no abrí** (credenciales, llaves y respaldos):
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un .pem es una llave o una credencial.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un .zip es un respaldo.

**Una sugerencia sobre la estructura (no moví nada):** el motor dice que las tres revisiones de `80-revisiones/` (de INC-OGL-101, 102 y 103) irían en `70-incidentes/`. Las procesé donde están.

**Respuestas tomadas de los documentos:**
- **Plazos de contención** (política de respuesta a incidentes, sección 5): crítica 4 h, alta 24 h, media 72 h y baja 168 h.
- **Revisión posterior** (sección 7): dentro de los 15 días calendario siguientes al cierre.
- **Matriz de notificaciones:**
  - Agencia Nacional de Hidrocarburos: incidentes críticos, 24 h.
  - Autoridad de protección de datos: cuando hay datos personales, 72 h.
  - Clientes afectados: cuando hay clientes afectados, 72 h.
  - Comité de riesgos: todos los incidentes, 48 h.
- **Calendario de continuidad:**
  - Plan de continuidad del negocio: cada 365 días.
  - Recuperación del centro de datos alterno: cada 180 días.
  - Restauración del SCADA de producción: cada 90 días.
  - Restauración del correo corporativo: cada 90 días.
  - Restauración de la base de clientes: cada 180 días.
- **Estado:** `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica`, fuera de los documentos.

**Términos 1.6.** Los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-1.8.0-2026-10-15.md` y en su `.pdf`. La configuración está en `.criterio/resiliencia/900555812/config.json` y se validó sin problemas.

**Primera ficha.** Procesé 6 incidentes con sus 9 constancias de notificación, 3 revisiones posteriores y 4 informes de pruebas de continuidad. El motor encontró 8 señales: 3 aparecen en este reporte; las 2 notificaciones tardías y las 3 pruebas vencidas se ven con `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

---

# La línea de tiempo de cada incidente · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OGL-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-OGL-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-OGL-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-OGL-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-OGL-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-OGL-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-OGL-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-OGL-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-OGL-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-OGL-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-OGL-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-OGL-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-OGL-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-OGL-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-OGL-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no había quien lo diera; a mano se corre con `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.