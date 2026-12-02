# /criterio-resilience:notifications 

Dos notificaciones de la matriz quedaron mal en este periodo: una se hizo tarde y otra no se registró. Los términos están vigentes (aceptados en la versión 1.8.0).

# Las notificaciones · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo 1.8.0

## Lo que hay que atender

| # | Qué | Cita |
|---|---|---|
| 1 | INC-OGL-103 → Agencia Nacional de Hidrocarburos: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)) | `00-referencia/matriz-notificaciones.csv` fila 2 · `70-incidentes/INC-OGL-103_notificacion-agencia-nacional-de-hidrocarburos.pdf` |
| 2 | INC-OGL-104 → Clientes afectados: la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación | `00-referencia/matriz-notificaciones.csv` fila 4 · `70-incidentes/INC-OGL-104_informe.docx`, línea de tiempo |

## El resultado

| Incidente | Destinatario | Tope | Hecha | A tiempo |
|---|---|---|---|---|
| INC-OGL-105 | Comité de riesgos | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-OGL-101 | Agencia Nacional de Hidrocarburos | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-OGL-101 | Comité de riesgos | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-OGL-102 | Comité de riesgos | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-OGL-103 | Agencia Nacional de Hidrocarburos | 2026-09-23T07:30 | 2026-09-23T13:30 | **no** |
| INC-OGL-103 | Autoridad de protección de datos | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-OGL-103 | Comité de riesgos | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-OGL-106 | Comité de riesgos | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-OGL-104 | Clientes afectados | 2026-10-04T11:00 | — | **no** |
| INC-OGL-104 | Comité de riesgos | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

Los destinatarios y los plazos los fija la matriz de la organización. Ninguna notificación la hace el agente.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido, por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido, .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido, .zip es una llave, una credencial o un respaldo.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/matriz-notificaciones.csv`
- `70-incidentes/INC-OGL-103_notificacion-agencia-nacional-de-hidrocarburos.pdf`
- `70-incidentes/INC-OGL-104_informe.docx`, línea de tiempo

La corrida quedó registrada como `2026-10-15-notifications-1`. La salida está en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica/corridas/salida-notifications.md`.

Los términos ya estaban aceptados en la versión 1.8.0, así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez.