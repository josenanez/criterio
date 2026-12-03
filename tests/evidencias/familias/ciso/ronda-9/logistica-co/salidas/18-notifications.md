# /criterio-resilience:notifications 

Dos notificaciones que pide la matriz se hicieron tarde o no se hicieron. Los términos estaban vigentes, así que no hizo falta registrar la aceptación.

Ninguna notificación la hace el agente. Quién notifica y qué se hace es de una persona.

# Las notificaciones · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 2.0.1 · **Comando:** `notifications`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Notificación tardía (`incident_notification_late`) | INC-OLC-103 → Superintendencia de Transporte: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | `00-referencia/matriz-notificaciones.csv` fila 2 · `70-incidentes/INC-OLC-103_notificacion-superintendencia-de-transporte.pdf` |
| 2 | Notificación sin hacer (`incident_notification_late`) | INC-OLC-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | `00-referencia/matriz-notificaciones.csv` fila 4 · `70-incidentes/INC-OLC-104_informe.docx`, línea de tiempo (cierre: abierto) |

## El resultado

| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |
|---|---|---|---|---|---|
| INC-OLC-105 | Comité de riesgos | Política de respuesta a incidentes | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-OLC-101 | Superintendencia de Transporte | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-OLC-101 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-OLC-102 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-OLC-103 | Superintendencia de Transporte | Reglamento sectorial de ciberseguridad (sintético) | 2026-09-23T07:30 | 2026-09-23T13:30 | no |
| INC-OLC-103 | Autoridad de protección de datos | Ley de protección de datos (sintética) | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-OLC-103 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-OLC-106 | Comité de riesgos | Política de respuesta a incidentes | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-OLC-104 | Clientes afectados | Política de comunicación con clientes | 2026-10-04T11:00 | — | no |
| INC-OLC-104 | Comité de riesgos | Política de respuesta a incidentes | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión (por su nombre es una credencial o una llave).
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión (.pem es una llave, una credencial o un respaldo).
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión (.zip es una llave, una credencial o un respaldo).

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones.csv`
- `70-incidentes/INC-OLC-103_notificacion-superintendencia-de-transporte.pdf`
- `70-incidentes/INC-OLC-104_informe.docx`, línea de tiempo (cierre: abierto)

La corrida quedó registrada como `2026-10-15-notifications-1`. Lo mostrado está en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/corridas/salida-notifications.md`, y el reporte del motor en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico/resiliencia/2026-10/reporte-notifications.md`.