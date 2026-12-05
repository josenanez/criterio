# /criterio-revenue:revenue-setup comercial/MBA120315KT4-manufacturas-del-bajio

Valeria quedó instalada para Manufacturas del Bajío (MBA120315KT4, MX, MXN), periodo 2026-10. El primer cruce de lo ganado contra lo firmado y lo facturado ya salió.

Nadie contestó preguntas en esta sesión, así que tomé las respuestas que sugieren los documentos. No dejé la marca `_CRITERIO_COMERCIAL.txt` ni programé el reloj, porque nadie los autorizó. A mano se corre `/criterio-revenue:revenue-wake`.

- **Exportaciones del CRM:** las 3 son Salesforce (fechas mes/día/año), con 19 filas cada una y sin columnas faltantes.
- **Fichas de Fidel y Clara:** usé `estado-legal/MBA120315KT4-manufacturas-del-bajio/contratos` y `estado-finanzas/MBA120315KT4-manufacturas-del-bajio`. Las encontré en el espacio de trabajo.
- **Plazo de facturación:** 30 días. Las comisiones no se publican en Rostrum.
- **Términos:** versión 1.6, aceptada por José Francisco Ñáñez el 2026-11-05. El comprobante está en `.criterio/terminos/aceptacion-criterio-revenue-1.7.0-2026-11-05.md` y en `.pdf`.
- **Cotizaciones:** las 5 pasaron a la ficha del periodo (`estado-comercial/…/ingresos/2026-10/ficha.json`). COT-1401 (10 % de descuento) no trae aprobación escrita, así que esos campos quedaron vacíos.

El cruce 2026-10 señala 6 puntos de atención en el reporte de la venta a la factura:

| Señal | Qué | Monto (MXN) |
|---|---|---|
| Firmado sin factura | CTR-1405, vencido desde 2026-10-10 | 960,000 |
| Firmado sin factura | CTR-1432, vencido desde 2026-10-10 | 600,000 |
| Firmado sin factura | CTR-1431, vencido desde 2026-10-09 | 480,000 |
| Firmado sin factura | CTR-1430, vencido desde 2026-10-08 | 360,000 |
| Ganada sin contrato | OPP-1431 | 480,000 |
| Ganada sin contrato | OPP-1430 | 360,000 |

OPP-1401 y OPP-1402 ya tienen su contrato y su factura. CTR-1403 sigue dentro del plazo de facturación, hasta el 2026-11-19.

El motor contó 11 señales en total. Además de las 6 anteriores hay 3 descuentos fuera de política, 1 línea facturada con precio distinto de la lista y 1 producto fuera de la lista. Esas 5 las revisan `/criterio-revenue:discount-check` y `/criterio-revenue:price-list-check`.

El reporte completo y lo que te mostré quedaron guardados, y la corrida quedó registrada:
- `estado-comercial/MBA120315KT4-manufacturas-del-bajio/ingresos/2026-10/reporte-won-to-invoice.md`
- `estado-comercial/MBA120315KT4-manufacturas-del-bajio/corridas/salida-revenue-setup.md`

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.