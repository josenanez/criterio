# /criterio-resilience:notifications 

Tres notificaciones de la matriz quedaron tarde o sin hacer. Ninguna la hace el agente: quién notifica es de una persona.

# Las notificaciones · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

Los términos estaban vigentes (aceptados en 1.8.0), así que no hizo falta registrar la aceptación. El corte es 2026-10-15.

## Lo que hay que atender

| # | Qué | Cita |
|---|---|---|
| 1 | INC-PBS-103 → ANP: notificado el 2026-09-23T13:30, 6 horas después del plazo de 24 horas. | `matriz-notificaciones.xlsx` fila 2 · `INC-PBS-103_notificacion-anp.pdf` |
| 2 | INC-PBS-103 → ANPD: notificado el 2026-09-27T23:30, 47.5 horas después del plazo de 3 días hábiles. | `matriz-notificaciones.xlsx` fila 3 · `INC-PBS-103_notificacion-anpd.pdf` |
| 3 | INC-PBS-104 → Clientes afectados: la matriz pide 72 horas (tope 2026-10-04T11:00) y la ficha no registra la notificación. | `matriz-notificaciones.xlsx` fila 5 · `INC-PBS-104_informe.docx` |

## El resultado

Las otras 8 notificaciones de la matriz se hicieron a tiempo. Son las del comité de riesgos en los incidentes 101, 102, 103, 104, 105 y 106, la de ANP en el 101 y la de los titulares afectados en el 103.

## No se pudo procesar

Tres archivos quedaron excluidos por ser credenciales, llaves o respaldos, y no se abrieron:
- `credenciales-vpn.txt`
- `servidor-web.pem`
- `respaldo-correo-2026-06-20.zip`

## Preguntas que hizo

Fueron tres, y se tomó la respuesta sugerida por los documentos en cada una. Confirmaron los plazos de contención y revisión de la política, la matriz de notificaciones vigente y el calendario de continuidad.

La salida quedó en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-notifications.md`. La corrida quedó registrada como `2026-10-15-notifications-1`, con 9 hallazgos. El reporte completo está en `resiliencia/2026-10/reporte-notifications.md`, en la misma carpeta de estado.

Dejé la salida registrada con un resumen corto y el reporte del motor. Esta respuesta es más corta que esa salida, porque quita las columnas vacías y la lista de fuentes.