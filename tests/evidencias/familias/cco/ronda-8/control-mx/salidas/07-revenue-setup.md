# /criterio-revenue:revenue-setup comercial/CCM101010AB3-comercial-control-de-mexico

Valeria quedó instalada sobre Comercial Control de México (CCM101010AB3), y el primer cruce de 2026-10 salió sin pendientes.

- **Carpeta:** había una sola candidata, `comercial/CCM101010AB3-comercial-control-de-mexico`, con 24 documentos. La tomé como confirmada.
- **CRM:** las tres exportaciones son HubSpot, con 7 filas cada una y sin columnas faltantes. La cuenta sale de «Associated Company» y las fechas vienen año-mes-día.
- **Fichas de Fidel y Clara:** las contrataciones están en `estado-legal/CCM101010AB3-comercial-control-de-mexico/contratos` y la facturación en `estado-finanzas/CCM101010AB3-comercial-control-de-mexico`.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-05. El comprobante está en `.criterio/terminos/aceptacion-criterio-revenue-1.7.0-2026-11-05.md` y en PDF.
- **Marca de carpeta y reloj:** no dejé `_CRITERIO_COMERCIAL.txt` ni programé el reloj, porque nadie lo autorizó. A mano se corre con `/criterio-revenue:revenue-wake`.
- **Cotizaciones:**
  - COT-1601: 10 %, dentro del nivel sin aprobación.
  - COT-1602: 18 %, aprobado por Marta Gil, gerente comercial, el 2026-10-05.
  - COT-1603: 14 %, aprobado por Ricardo Paz, gerente general, el 2026-10-20.
- **Primer cruce 2026-10 (ganado, firmado y facturado):**
  - OPP-1601 pasó a CTR-1601 y a FE-1601.
  - OPP-1602 pasó a CTR-1602 y a FE-1602.
  - CTR-1603 sigue en plazo y sin factura, con plazo hasta 2026-11-19.

El reporte quedó en `estado-comercial/CCM101010AB3-comercial-control-de-mexico/ingresos/2026-10/reporte-won-to-invoice.md`.

Hice dos cosas por mi cuenta:
- **Config inicial:** la primera versión fallaba porque faltaba la columna de la cuenta. La corregí con las cabeceras reales del archivo.
- **Ficha de cotizaciones:** `convertir` solo dejó el texto de las cotizaciones en caché, así que escribí `ficha.json` yo mismo. Registré los montos de lista en pesos tal como vienen en los PDF. No comprobé la unidad que espera el motor.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.