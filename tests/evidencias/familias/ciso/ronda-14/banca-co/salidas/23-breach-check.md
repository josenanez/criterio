# /criterio-resilience:breach-check 

Corrí `breach-check` para el periodo 2026-10, con fecha de corte 2026-10-15, y quedó registrada. El incidente INC-BCO-103 tiene cuatro señales abiertas.

Los términos ya estaban vigentes (versión 1.6, aceptados con la versión 2.5.0), así que no registré ninguna aceptación nueva.

1. **Alcance del robo:** a los 23 días de detectado el robo (2026-09-22), el informe aún no tiene las categorías ni el volumen de lo extraído. El motor cuenta 13 días de retraso.
2. **Extorsión:** la amenaza de publicación tiene fecha del 2026-10-19 y no hay acta de decisión del comité de crisis en la carpeta.
3. **Permanencia:** la primera evidencia es del 2026-07-08 y la detección del 2026-09-22, 76 días después. El umbral es de 30 días, es decir, 46 días de exceso.
4. **Servicios restringidos:** el Portal de clientes se restringió para contener el incidente y no tiene plan de continuidad en el calendario.

INC-BCO-101 no generó señales.

No se abrieron tres archivos por ser credenciales, llaves o respaldos: `credenciales-vpn.txt`, `servidor-web.pem` y `respaldo-correo-2026-06-20.zip`.

Las dos preguntas del reporte (alcance de los datos extraídos y acta del comité) quedaron sin respuesta. La sesión no tenía interfaz y los documentos tampoco las responden.

La salida completa está en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-breach-check.md`. La corrida quedó registrada como `2026-10-15-breach-check-1`, con 13 hallazgos.

Antes de escribir el archivo creé por error una carpeta `corridas` vacía dentro de `.criterio/`, y ya la borré.