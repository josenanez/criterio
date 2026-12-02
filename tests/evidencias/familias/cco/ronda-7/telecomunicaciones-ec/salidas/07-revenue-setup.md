# /criterio-revenue:revenue-setup comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas

Soy Valeria. Pongo cada venta al lado de su política, su contrato y su factura; no apruebo descuentos ni liquido comisiones.

Valeria quedó instalada. El primer cruce encontró 3 ventas ganadas sin contrato firmado y 3 contratos firmados sin factura dentro del plazo. Como la sesión no tenía a nadie que respondiera, tomé cada respuesta de los documentos.

**Carpeta:** hay una sola candidata, `comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas`, con 00-referencia/, 10-crm/, 20-comite/, 30-evidencia/, 40-cotizaciones/ y 50-comisiones/. La tomé.

**Respuestas tomadas de los documentos:**
- **Entidad:** Telecomunicaciones Empresariales del Pichincha Sintéticas, RUC 1790345688001, Ecuador, USD. Es la misma que ya había fijado el setup de Augusto.
- **Periodo:** 2026-10.
- **Referencias:** están la matriz de descuentos (3 niveles), el plan de comisiones y la tabla de cuentas. Las 11 cuentas traen su identificación; no falta ninguna.
- **CRM:** las 3 exportaciones (2026-10-01, 2026-10-16 y 2026-11-03) son de Dynamics 365 Sales. Cada una tiene 18 filas y ninguna columna faltante.
- **Fichas de Fidel:** `estado-legal/1790345688001-…/contratos`. Comprobé que existe y tiene 7 contratos.
- **Fichas de Clara:** `estado-finanzas/1790345688001-…`. Comprobé que existe y tiene los cierres de 2026-09 y 2026-10.
- **Plazo y comisiones:** se factura a 30 días (el valor por omisión) y las comisiones no se publican en Rostrum.
- **Dónde guardo lo que encuentro:** `estado-comercial/1790345688001-…`.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-11-05. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-revenue-1.6.0-2026-11-05.md` y su `.pdf`.
- **Marca:** dejé `_CRITERIO_COMERCIAL.txt` en la carpeta comercial.

**Cotizaciones:** procesé las 5 de `40-cotizaciones/` y las llevé a la ficha de 2026-10. COT-2901 no trae aprobación escrita, así que ese dato quedó vacío.

**El primer cruce:**
- **Ganadas sin contrato en las fichas de Fidel:** OPP-2908 (80,000.00), OPP-2929 (64,000.00) y OPP-2928 (48,000.00).
- **Firmados sin factura en las fichas de Clara:** CTR-2905 (128,000.00), CTR-2931 (64,000.00) y CTR-2930 (48,000.00). Los tres ya pasaron su plazo de facturación.
- **Facturadas completas:** OPP-2901 y OPP-2902 van de ganada a contrato y a factura.
- **En plazo:** CTR-2903 todavía puede facturarse.
- **Descuentos:** el cálculo marcó además 3 descuentos fuera de la política. No salen en este reporte, sino en `/criterio-revenue:discount-check`.

El reporte completo del motor está en `estado-comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas/ingresos/2026-10/reporte-won-to-invoice.md`.

**Cuándo vuelvo:** sin reloj, porque nadie podía confirmar una tarea programada. Para correrlo a mano: `/criterio-revenue:revenue-wake`.

La corrida quedó registrada como `2026-11-05-revenue-setup-1`. Lo que se mostró está en `estado-comercial/1790345688001-telecomunicaciones-empresariales-del-pichincha-sinteticas/corridas/salida-revenue-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.