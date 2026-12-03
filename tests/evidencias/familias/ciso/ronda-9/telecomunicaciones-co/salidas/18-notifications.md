# /criterio-resilience:notifications 

Dos notificaciones de la matriz quedaron mal, una tarde y otra sin hacer. Los términos estaban vigentes (aceptados en la versión 2.0.1), así que no hizo falta registrar la aceptación.

# Las notificaciones · Operador de Fibra del Pacífico Sintético · periodo 2026-10

Fecha de corte: 2026-10-15.

## Lo que hay que atender

1. **INC-OFP-103 → Comisión de Regulación de Comunicaciones:** se notificó el 2026-09-23T13:30. Eso fue 6 horas después del plazo de 24 horas, que vencía el 2026-09-23T07:30 (Reglamento sectorial de ciberseguridad, sintético). Fuentes: `00-referencia/matriz-notificaciones.xlsx` fila 2 y `70-incidentes/INC-OFP-103_notificacion-comision-de-regulacion-de-comunicaciones.pdf`.
2. **INC-OFP-104 → Clientes afectados:** la matriz pide notificar en 72 horas (Política de comunicación con clientes). El tope era el 2026-10-04T11:00 y la ficha no registra ninguna notificación. Fuentes: `00-referencia/matriz-notificaciones.xlsx` fila 4 y `70-incidentes/INC-OFP-104_informe.docx`, línea de tiempo.

## El resultado

De las 10 notificaciones que pide la matriz, 8 se hicieron a tiempo. Esas 8 son las de Comité de riesgos (INC-OFP-105, 101, 102, 103, 106 y 104), la de INC-OFP-101 a la Comisión y la de INC-OFP-103 a la Autoridad de protección de datos. Las dos tardías son las de arriba.

Quién notifica y qué se hace ahora es decisión de una persona. El agente no notifica a nadie.

## Lo que no se pudo procesar

Estos tres archivos están excluidos por ser credenciales, llaves o respaldos. No se abrieron:
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

## Las preguntas que hizo

Ninguna en esta corrida.

## Archivos y registro

- El reporte completo está en `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico/resiliencia/2026-10/reporte-notifications.md`.
- La salida mostrada está guardada en `corridas/salida-notifications.md`.
- La corrida quedó registrada como `2026-10-15-notifications-1`, con 8 hallazgos.