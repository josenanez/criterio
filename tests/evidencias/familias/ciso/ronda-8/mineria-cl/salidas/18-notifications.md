# /criterio-resilience:notifications 

Los términos están vigentes y el reporte lo escribió el motor. Hay dos notificaciones de la matriz que se hicieron tarde o no se hicieron. Quién notifica y qué se hace es de una persona.

# Las notificaciones · Minera del Desierto de Atacama (sintética) · periodo 2026-10

**Entidad:** Minera del Desierto de Atacama (sintética) (766123458) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 1.8.0 · **Comando:** `notifications`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Notificación de la matriz hecha tarde o sin hacer (`incident_notification_late`) | INC-MDC-103 → Servicio Nacional de Geología y Minería: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | `00-referencia/matriz-notificaciones.csv` fila 2 · `70-incidentes/INC-MDC-103_notificacion-servicio-nacional-de-geologia-y-mineria.pdf` |
| 2 | Notificación de la matriz hecha tarde o sin hacer (`incident_notification_late`) | INC-MDC-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | `00-referencia/matriz-notificaciones.csv` fila 4 · `70-incidentes/INC-MDC-104_informe.docx, línea de tiempo` |

## El resultado

| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |
|---|---|---|---|---|---|
| INC-MDC-105 | Comité de riesgos | Política de respuesta a incidentes | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-MDC-101 | Servicio Nacional de Geología y Minería | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-MDC-101 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-MDC-102 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-MDC-103 | Servicio Nacional de Geología y Minería | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-23T07:30 | 2026-09-23T13:30 | no |
| INC-MDC-103 | Autoridad de protección de datos | Ley de protección de datos (sintética) | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-MDC-103 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-MDC-106 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-MDC-104 | Clientes afectados | Política de comunicación con clientes | 2026-10-04T11:00 | — | no |
| INC-MDC-104 | Comité de riesgos | Política de respuesta a incidentes | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

La matriz es de la organización: los destinatarios y los plazos que exige cada norma los fija ella. Ninguna notificación la hace el agente.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (credencial o llave por su nombre)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es llave, credencial o respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es llave, credencial o respaldo)

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones.csv`
- `70-incidentes/INC-MDC-103_notificacion-servicio-nacional-de-geologia-y-mineria.pdf`
- `70-incidentes/INC-MDC-104_informe.docx, línea de tiempo`

La corrida quedó registrada como `2026-10-15-notifications-1`. La salida está en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/corridas/salida-notifications.md`.

Dos cosas que no coinciden con lo que pedía la prueba:
- **Términos:** no los registré a nombre de José Francisco Ñáñez, porque el motor ya los daba por vigentes (aceptada 1.8.0). Por eso `/criterio-resilience:resilience-setup` no tuvo que registrar nada.
- **Resumen de la salida:** en la copia guardada acorté las líneas de "Lo lo que no se pudo procesar" y quité las columnas vacías (monto, responsable, días). El reporte del motor completo está en `resiliencia/2026-10/reporte-notifications.md`. Si hace falta que `salida-notifications.md` sea idéntica al reporte, hay que volver a escribirla con el texto íntegro.