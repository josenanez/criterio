# /criterio-resilience:notifications 

Dos notificaciones de la matriz se hicieron tarde o no se hicieron. Ninguna la hizo el agente.

# Las notificaciones · Constructora del Istmo Sintética · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Amparo 2.0.1. Los términos 1.6 ya estaban vigentes, así que no registré ninguna aceptación nueva. El motor no hizo ninguna pregunta.

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Notificación tardía (`incident_notification_late`) | INC-CIS-103 → CSIRT Panamá: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | `00-referencia/matriz-notificaciones.csv` fila 2 · `70-incidentes/INC-CIS-103_notificacion-csirt-panama.pdf` |
| 2 | Notificación sin hacer (`incident_notification_late`) | INC-CIS-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | `00-referencia/matriz-notificaciones.csv` fila 4 · `70-incidentes/INC-CIS-104_informe.docx, línea de tiempo` |

## El resultado

| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |
|---|---|---|---|---|---|
| INC-CIS-105 | Comité de riesgos | Política de respuesta a incidentes | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-CIS-101 | CSIRT Panamá | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-CIS-101 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-CIS-102 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-CIS-103 | CSIRT Panamá | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-23T07:30 | 2026-09-23T13:30 | no |
| INC-CIS-103 | Autoridad de protección de datos | Ley de protección de datos (sintética) | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-CIS-103 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-CIS-106 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-CIS-104 | Clientes afectados | Política de comunicación con clientes | 2026-10-04T11:00 | — | no |
| INC-CIS-104 | Comité de riesgos | Política de respuesta a incidentes | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

La matriz es de la organización: los destinatarios y los plazos que exige cada norma los fija ella.

## Lo que no se pudo procesar

Estos tres archivos quedaron excluidos y no se abrieron, porque por su nombre o su extensión son credenciales, llaves o respaldos:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones.csv`
- `70-incidentes/INC-CIS-103_notificacion-csirt-panama.pdf`
- `70-incidentes/INC-CIS-104_informe.docx, línea de tiempo`

La corrida quedó registrada como `2026-10-15-notifications-1`. El reporte está en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica/resiliencia/2026-10/reporte-notifications.md`.

La salida que te mostré está en `corridas/salida-notifications.md`, dentro de la misma carpeta de estado. Ahí agregué una línea de resumen antes del encabezado.