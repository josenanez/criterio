# /criterio-resilience:resilience-setup seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

**Carpeta:** 1. `seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`. Ya tiene la marca `_CRITERIO_SEGURIDAD.txt` y la estructura completa, de 00-referencia/ a 90-continuidad/. Era la única candidata y la tomé con el sí de la prueba.

**Lo que no abro:** `00-referencia/credenciales-vpn.txt`, que por su nombre es una credencial; `10-controles/A.8.24_certificados/servidor-web.pem`, que es una llave o un certificado; y `90-continuidad/respaldo-correo-2026-06-20.zip`, que es un respaldo.

**Orden sugerido:** el motor sugiere mover `INC-CAT-101`, `102` y `103_revision.md` de `80-revisiones/` a `70-incidentes/`. No los moví y los procesé donde están.

**Respuestas que tomé de los documentos:**
- **Entidad:** Autoridad de Catastro del Istmo (sintética), identificación 15578901222021, Panamá. Periodo 2026-10. Son los mismos datos que ya fijaron Alexis y Guillermo.
- **Contención:** crítica 4 h, alta 24 h, media 72 h y baja 168 h, según la política de respuesta a incidentes, §5.
- **Revisión posterior:** 10 días calendario después del cierre, según la misma política, §7.
- **Matriz de notificaciones:**
  - CSIRT Panamá: incidentes críticos, 24 h.
  - Autoridad de protección de datos: cuando hay datos personales, 72 h.
  - Clientes afectados: cuando hay clientes afectados, 72 h.
  - Comité de riesgos: todos los incidentes, 48 h.
- **Calendario:** las 5 pruebas con su tipo y su frecuencia.
- **Estado:** `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`.
- **Marca:** la carpeta ya estaba marcada, así que no la volví a marcar.

**Términos (versión 1.6):** los mostré tal cual. Quedan aceptados por José Francisco Ñáñez con fecha 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-resilience-2.0.1-2026-10-15.md` y en `.pdf`.

**Configuración:** `.criterio/resiliencia/15578901222021/config.json`. Se validó sin problemas.

Procesé 6 incidentes, 3 revisiones posteriores y 4 pruebas de continuidad. El motor encontró 8 señales en total. Este reporte muestra las de la línea de tiempo; las de notificaciones y continuidad las muestran `/criterio-resilience:notifications` y `/criterio-resilience:continuity-tests`.

# La línea de tiempo de cada incidente · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-CAT-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-CAT-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-CAT-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-CAT-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-CAT-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 10 días | — | — | 41 | `70-incidentes/INC-CAT-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 10 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-CAT-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30.00 | 168.00 | 2026-08-25 | — |
| INC-CAT-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3.50 | 4.00 | 2026-09-08 | 2026-09-12 |
| INC-CAT-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30.00 | 24.00 | 2026-09-15 | 2026-09-20 |
| INC-CAT-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3.50 | 4.00 | 2026-09-26 | 2026-09-30 |
| INC-CAT-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24.00 | — | — |
| INC-CAT-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20.00 | 72.00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-CAT-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-CAT-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-CAT-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie lo dio. Para correrlo a mano: `/criterio-resilience:resilience-wake`.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.