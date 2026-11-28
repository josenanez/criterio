# /criterio-resilience:notifications 

Dos notificaciones de la matriz no salieron como pide. Ninguna la hace el agente; quién notifica es de una persona.

# Las notificaciones · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Agente:** Amparo, versión 1.6.0

Los términos ya estaban vigentes (versión 1.6), así que no hizo falta registrar una aceptación nueva.

## Lo que hay que atender

| # | Qué | Cita |
|---|---|---|
| 1 | **INC-BCN-103 → Superintendencia de Bancos de Panamá:** se notificó el 2026-09-23T13:30, 6 horas después del plazo de 24 horas (Reglamento sectorial de ciberseguridad (sintético)). | `00-referencia/matriz-notificaciones.xlsx` fila 2 · `70-incidentes/INC-BCN-103_notificacion-superintendencia-de-bancos-de-panama.pdf`, radicado INC-BCN-103-N1 |
| 2 | **INC-BCN-104 → Clientes afectados:** la matriz pide notificar en 72 horas (Política de comunicación con clientes) y la ficha no registra la notificación. | `00-referencia/matriz-notificaciones.xlsx` fila 4 · `70-incidentes/INC-BCN-104_informe.docx`, línea de tiempo (cierre: abierto) |

## El resultado

| Incidente | Destinatario | Tope | Hecha | A tiempo |
|---|---|---|---|---|
| INC-BCN-105 | Comité de riesgos | 2026-08-20T10:00 | 2026-08-18T22:00 | sí |
| INC-BCN-101 | Superintendencia de Bancos de Panamá | 2026-09-04T09:10 | 2026-09-04T09:10 | sí |
| INC-BCN-101 | Comité de riesgos | 2026-09-05T09:10 | 2026-09-03T15:10 | sí |
| INC-BCN-102 | Comité de riesgos | 2026-09-12T14:00 | 2026-09-11T00:00 | sí |
| INC-BCN-103 | Superintendencia de Bancos de Panamá | 2026-09-23T07:30 | 2026-09-23T13:30 | **no** |
| INC-BCN-103 | Autoridad de protección de datos | 2026-09-25T07:30 | 2026-09-23T23:30 | sí |
| INC-BCN-103 | Comité de riesgos | 2026-09-24T07:30 | 2026-09-22T12:30 | sí |
| INC-BCN-106 | Comité de riesgos | 2026-09-30T16:45 | 2026-09-28T20:45 | sí |
| INC-BCN-104 | Clientes afectados | 2026-10-04T11:00 | — | **no** |
| INC-BCN-104 | Comité de riesgos | 2026-10-03T11:00 | 2026-10-01T19:00 | sí |

La matriz es de la organización: ella fija los destinatarios y los plazos de cada norma.

## No se pudo procesar

Estos tres archivos se excluyeron por omisión y no se abrieron:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

**Preguntas que hizo:** ninguna.

**Fuentes:** `00-referencia/matriz-notificaciones.xlsx`, la notificación de INC-BCN-103 (radicado INC-BCN-103-N1) y el informe de INC-BCN-104.

La salida completa quedó en `estado-seguridad/15566543222013-banco-del-canal-sintetico/corridas/salida-notifications.md`. La corrida quedó registrada como `2026-10-15-notifications-1`, con 8 hallazgos.