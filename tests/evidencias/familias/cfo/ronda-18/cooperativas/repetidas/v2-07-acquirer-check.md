# /criterio-finance:acquirer-check 

En 2026-09 no hay adquirentes ni pasarelas que revisar, así que la revisión de ventas contra liquidaciones no tiene nada que cruzar. Los términos (versión 1.6) ya estaban vigentes y aceptados a nombre de José Francisco Ñáñez el 2026-10-06, y la corrida quedó registrada.

- **Lo que falta:** no existe `70-operaciones/adquirentes/` en el periodo, y `00-referencia/` no trae `tarifas-adquirentes`. Sin ventas, liquidaciones ni tarifa pactada no hay lotes, netos ni comisiones que contrastar, y no supuse ninguno. Si la cooperativa cobra con tarjeta o pasarela, hay que cargar el detalle de cada adquirente y su contrato o tarifa.
- **Dos señales que salieron, ajenas a adquirentes:**
  - Falta el extracto del periodo de pacifico-2302.
  - Falta el auxiliar del periodo de la cuenta puente 2905-por-aplicar.

  Se atienden con `/criterio-finance:bank-reconcile` y `/criterio-finance:account-reconcile`.
- **Reporte y registro:**
  - El motor escribió el reporte en `estado-finanzas/1790012345001-cooperativa-sierra-alta/cierre/2026-09/reporte-acquirer-check.md`.
  - Lo que le mostré a la persona está en `corridas/salida-acquirer-check.md`.
  - La corrida quedó registrada como `2026-10-06-acquirer-check-1`; el registro dice 9 hallazgos, aunque el reporte solo muestra 2 señales.