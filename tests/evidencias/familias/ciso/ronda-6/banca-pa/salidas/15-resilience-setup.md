# /criterio-resilience:resilience-setup seguridad/15566543222013-banco-del-canal-sintetico

Soy Amparo. Pongo cada incidente al lado de los plazos que se comprometieron y cada prueba de continuidad al lado de su calendario; no notifico a nadie.

Amparo quedó instalada para el Banco del Canal Sintético. La configuración está validada, los términos registrados y el primer reporte salió. Como es una prueba sin nadie que conteste, tomé de los documentos cada respuesta sugerida.

- **Carpeta:** había una sola, `seguridad/15566543222013-banco-del-canal-sintetico`. Ya tenía su marca y las diez carpetas de la estructura, así que la tomé y no la volví a marcar.
- **Lo que no abrí:** `00-referencia/credenciales-vpn.txt` (por su nombre es una credencial), `10-controles/A.8.24_certificados/servidor-web.pem` (una llave) y `90-continuidad/respaldo-correo-2026-06-20.zip` (un respaldo). Conviene sacarlos de la carpeta de evidencia.
- **Archivos "fuera de lugar":** el inventario dice que las tres revisiones de `80-revisiones/` irían en `70-incidentes/`. La estructura recomendada pone las revisiones en `80-revisiones/`, así que no moví nada.
- **Entidad:** Banco del Canal Sintético, RUC 15566543222013, Panamá, USD. Ya la habían fijado los otros dos agentes de seguridad (Alexis y Guillermo).
- **Periodo:** 2026-10.
- **Plazos de contención** (`politica-respuesta-incidentes.docx`, sección 5): crítica 4 h, alta 24 h, media 72 h y baja 168 h.
- **Revisión posterior** (sección 7): dentro de los 15 días calendario siguientes al cierre.
- **Matriz de notificaciones:** el motor reconoció todas las columnas, así que no hizo falta registrar nada en `columns`.
  - Superintendencia de Bancos de Panamá: crítica, 24 h.
  - Autoridad de protección de datos: datos personales, 72 h.
  - Clientes afectados: 72 h.
  - Comité de riesgos: todos los incidentes, 48 h.
- **Calendario de continuidad:** 5 pruebas, con las columnas reconocidas.
- **Términos:** los mostré tal cual, versión 1.6. Los aceptó José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-resilience-1.6.0-2026-10-15.md` y `.pdf`.
- **Configuración:** `.criterio/resiliencia/15566543222013/config.json`.
- **Ficha 2026-10:** 6 incidentes con 9 constancias de notificación, 3 revisiones y 4 pruebas.
- **Señales:** el motor encontró 8.
  - En el reporte de abajo: 2 incidentes contenidos fuera de plazo y 1 incidente sin revisión.
  - En `/criterio-resilience:notifications`: 2 notificaciones tarde.
  - En `/criterio-resilience:continuity-tests`: 1 prueba de continuidad vencida y 2 restauraciones vencidas.

# La línea de tiempo de cada incidente · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.6.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-BCN-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-BCN-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-BCN-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-BCN-106_informe.docx, línea de tiempo (contención: pendiente; cierre: abierto)` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-BCN-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-BCN-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-BCN-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30.00 | 168.00 | 2026-08-25 | — |
| INC-BCN-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3.50 | 4.00 | 2026-09-08 | 2026-09-12 |
| INC-BCN-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30.00 | 24.00 | 2026-09-15 | 2026-09-20 |
| INC-BCN-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3.50 | 4.00 | 2026-09-26 | 2026-09-30 |
| INC-BCN-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24.00 | — | — |
| INC-BCN-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20.00 | 72.00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `70-incidentes/INC-BCN-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-BCN-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-BCN-106_informe.docx, línea de tiempo (contención: pendiente; cierre: abierto)`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**Reloj:** no creé ninguna tarea programada porque nadie dio un sí explícito. Para correrlo a mano: `/criterio-resilience:resilience-wake`.
**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-15-resilience-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.