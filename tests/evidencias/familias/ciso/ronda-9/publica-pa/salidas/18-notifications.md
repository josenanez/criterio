# /criterio-resilience:notifications 

Dos notificaciones de la matriz quedaron tarde o sin hacer. El agente no notifica a nadie; quién notifica y qué se hace es de una persona.

# Las notificaciones · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `notifications`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Notificación tarde (`incident_notification_late`) | INC-CAT-103 → CSIRT Panamá: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | `00-referencia/matriz-notificaciones.xlsx` fila 2 · `70-incidentes/INC-CAT-103_notificacion-csirt-panama.pdf` |
| 2 | Notificación sin hacer (`incident_notification_late`) | INC-CAT-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | `00-referencia/matriz-notificaciones.xlsx` fila 4 · `70-incidentes/INC-CAT-104_informe.docx, línea de tiempo` |

## El resultado

| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |
|---|---|---|---|---|---|
| INC-CAT-105 | Comité de riesgos | Política de respuesta a incidentes | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-CAT-101 | CSIRT Panamá | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-CAT-101 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-CAT-102 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-CAT-103 | CSIRT Panamá | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-23T07:30 | 2026-09-23T13:30 | no |
| INC-CAT-103 | Autoridad de protección de datos | Ley de protección de datos (sintética) | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-CAT-103 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-CAT-106 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-CAT-104 | Clientes afectados | Política de comunicación con clientes | 2026-10-04T11:00 | — | no |
| INC-CAT-104 | Comité de riesgos | Política de respuesta a incidentes | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

La matriz es de la organización: los destinatarios y los plazos que exige cada norma los fija ella.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (credencial o llave)
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (llave, credencial o respaldo)
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (llave, credencial o respaldo)

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones.xlsx`
- `70-incidentes/INC-CAT-103_notificacion-csirt-panama.pdf`
- `70-incidentes/INC-CAT-104_informe.docx, línea de tiempo`

La corrida quedó registrada como `2026-10-15-notifications-1`. Usé la fecha de prueba 2026-10-15 en el reporte y en el registro. Los términos ya estaban vigentes (aceptada la versión 2.0.1), así que no tuve que registrar ninguna aceptación.