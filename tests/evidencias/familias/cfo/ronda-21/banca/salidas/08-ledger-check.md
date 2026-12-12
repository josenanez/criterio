# /criterio-finance:ledger-check 

El tie-out de 2026-09 no cuadra: el balance de comprobación tiene una diferencia de 5.000,00 entre débitos y créditos. Los términos (versión 1.6) ya estaban vigentes, así que no hubo que registrar la aceptación de nuevo.

Ejecuté el comando sin interfaz. Tomé 2026-09 como periodo porque es el último que tiene datos de contabilidad.

El reporte tiene tres señales, y las tres vienen de la cuenta 5305:

- **Débitos y créditos:** los débitos suman 253.437.700,00 y los créditos 253.432.700,00, una diferencia de 5.000,00.
- **Mayor contra balance:** el mayor no tiene movimientos para la 5305 (débitos 0,00 y créditos 0,00), pero el balance de comprobación le muestra 5.000,00 en débitos.
- **Saldo inicial más movimientos:** en la 5305, el saldo inicial más los movimientos no da el saldo final, que es 5.000,00.

Todo lo que llegó se procesó. El reporte no encontró saldos contrarios a la naturaleza de su cuenta. No corregí ni registré asientos; Clara solo lista lo que alguien debe revisar.

El motor registró la corrida con 11 hallazgos, frente a las tres señales del reporte. No revisé a qué corresponde esa diferencia de conteo.

Archivos, en `estado-finanzas/900123456-banco-andino/`:
- `cierre/2026-09/reporte-ledger-check.md`
- `corridas/salida-ledger-check.md`