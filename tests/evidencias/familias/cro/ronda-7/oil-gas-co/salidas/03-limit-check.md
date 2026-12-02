# /criterio-risk-appetite:limit-check 

Corrí `/limit-check` sobre el periodo 2026-11 y no encontró ningún exceso, porque ningún área ha reportado exposición de ese mes. El archivo de exposición de la carpeta es `exposicion_2026-10.xlsx`, que es del mes anterior.

Elegí 2026-11 porque es el mes de la fecha de la prueba y nadie indicó otro periodo. Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva.

**Lo que muestra el reporte (se muestra tal cual el del motor):**
- **Plazo:** el marco da 10 días después del cierre para reportar, hasta el 2026-12-10. A 2026-11-25 ningún reporte va tarde.
- **Sin exposición:** los 12 límites (L-01 a L-07, L-12, L-51, L-22, L-32 y L-42) quedan sin dato de exposición y aparecen como "no procesados".
- **Excedidos:** ninguno consta como excedido, pero eso es solo por falta de datos.
- **Con plan abierto:**
  - L-03 (concentración en el mayor comprador de crudo) tiene un plan que vence el 2027-01-31.
  - L-51 (cartera vencida de grandes clientes) tiene un plan que venció el 2026-10-20 y sigue abierto.

La salida completa quedó en `estado-riesgos/900555934-petrolera-de-los-llanos-orientales-sintetica/corridas/salida-limit-check.md`. La corrida quedó registrada como `2026-11-25-limit-check-1`, con 12 hallazgos.

Si lo que se quería revisar era el reporte de octubre, hay que correr el comando de nuevo con `--period 2026-10`.