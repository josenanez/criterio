# /criterio-resilience:incident-timeline 

Los términos están vigentes (versión 1.6, aceptada con la 1.8.0 instalada). El reporte lo escribió el motor y va tal cual. Dos incidentes están fuera del plazo de contención y uno está cerrado sin revisión posterior.

# La línea de tiempo de cada incidente · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Entidad:** Petroleira da Bacia de Santos (sintética) (45678912000155) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0 · **Comando:** `incident-timeline`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-PBS-102 · Acceso indebido a una cuenta privilegiada: alta, contenido en 30 horas y la política da 24 | — | — | — | `70-incidentes/INC-PBS-102_informe.docx, línea de tiempo` |
| 2 | Un incidente se contuvo después del plazo de su severidad en la política, o sigue sin contener pasado ese plazo (`incident_response_late`) | INC-PBS-106 · Malware en una estación de trabajo de finanzas: alta, detectado el 2026-09-28T16:45 y sin contención registrada; la política da 24 horas | — | — | — | `70-incidentes/INC-PBS-106_informe.docx, línea de tiempo` |
| 3 | Un incidente cerrado no tiene su revisión posterior dentro del plazo (`incident_without_review`) | INC-PBS-105: cerrado el 2026-08-25 y sin revisión posterior; la política da 15 días | — | — | 36 | `70-incidentes/INC-PBS-105_informe.docx, línea de tiempo` |

## El resultado

**Plazos de contención de la política:** critica 4 h · alta 24 h · media 72 h · baja 168 h · **Revisión posterior:** 15 días

| Incidente | Severidad | Detectado | Contenido | Horas | Plazo | Cerrado | Revisión |
|---|---|---|---|---|---|---|---|
| INC-PBS-105 · Correo de suplantación con un enlace malicioso | baja | 2026-08-18T10:00 | 2026-08-19T16:00 | 30,00 | 168,00 | 2026-08-25 | — |
| INC-PBS-101 · Ransomware contenido en un servidor de archivos | critica | 2026-09-03T09:10 | 2026-09-03T12:40 | 3,50 | 4,00 | 2026-09-08 | 2026-09-12 |
| INC-PBS-102 · Acceso indebido a una cuenta privilegiada | alta | 2026-09-10T14:00 | 2026-09-11T20:00 | 30,00 | 24,00 | 2026-09-15 | 2026-09-20 |
| INC-PBS-103 · Exfiltración de una base de datos de clientes | critica | 2026-09-22T07:30 | 2026-09-22T11:00 | 3,50 | 4,00 | 2026-09-26 | 2026-09-30 |
| INC-PBS-106 · Malware en una estación de trabajo de finanzas | alta | 2026-09-28T16:45 | — | — | 24,00 | — | — |
| INC-PBS-104 · Indisponibilidad del portal por denegación de servicio | media | 2026-10-01T11:00 | 2026-10-02T07:00 | 20,00 | 72,00 | — | — |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

- ¿Las horas de contención por severidad son crítica 4, alta 24, media 72 y baja 168, y la revisión posterior se hace dentro de 15 días calendario del cierre? → Sí, tomado de 00-referencia/politica-respuesta-incidentes.docx, secciones 5 y 7 (sesión de prueba sin interfaz: respuesta sugerida por el documento).
- ¿La matriz de notificaciones de 00-referencia/matriz-notificaciones.xlsx es la vigente, con sus columnas tal como están? → Sí, tal como está: el motor reconoce destinatario, cuando, plazo_horas, plazo_dias_habiles y norma (sesión de prueba sin interfaz: respuesta sugerida por el documento).
- ¿El calendario de continuidad es 00-referencia/calendario-continuidad.csv, con sus columnas tal como están? → Sí, tal como está (sesión de prueba sin interfaz: respuesta sugerida por el documento).

## Fuentes

- `70-incidentes/INC-PBS-102_informe.docx, línea de tiempo`
- `70-incidentes/INC-PBS-105_informe.docx, línea de tiempo`
- `70-incidentes/INC-PBS-106_informe.docx, línea de tiempo`
- Fuentes técnicas: F-04 (families/criterio-ciso/FUENTES.es.md)

---

**Corrida registrada:** `2026-10-15-incident-timeline-1`, con 9 hallazgos. La salida completa está en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-incident-timeline.md`.

**Sobre los términos:** el motor los dio como vigentes, así que no hizo falta mostrarlos ni registrar una aceptación nueva. Por eso no registré a José Francisco Ñáñez; el motor ya tenía la aceptación de la 1.8.0.

**Sobre el texto de apertura:** la primera línea del archivo de salida no es idéntica a la que te mostré arriba. En el archivo dice «Términos vigentes; el reporte salió del motor y se muestra tal cual. Hay incidentes que se contuvieron fuera de plazo o siguen sin contención, y uno cerrado sin revisión posterior.» Aquí te di un resumen más largo. Si el registro tiene que coincidir con lo mostrado palabra por palabra, hay que reescribir el archivo con el texto que viste.