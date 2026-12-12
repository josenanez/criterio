# /criterio-treasury:treasury-setup finanzas/900000001-distribuidora-control

Áurea quedó lista para Distribuidora Control (900000001). La primera posición de caja del periodo 2026-09 salió sin señales abiertas.

- **Cuentas y documentos:** vi 2 cuentas con extracto, andino-5301 y pacifico-5302. Hay programa de pagos, política de tesorería y registro de deuda.
- **Configuración:** la escribí en `.criterio/tesoreria/900000001/config.json`. Tomé la entidad y la moneda funcional (COP) de la configuración de Clara.
- **Umbrales y monedas:** dejé los de ejemplo (10 % de variación frente al pronóstico, 30 días al vencimiento y 10 % de margen de covenants). Los extractos traen la columna de moneda, así que no hay cuentas en otra moneda que declarar.
- **Estado:** quedó en `estado-finanzas/900000001-distribuidora-control`, fuera de la carpeta de documentos.
- **Términos:** aceptados por José Francisco Ñáñez para la versión 2.2.0 (términos 1.6). El comprobante en Markdown y PDF está en `.criterio/terminos/`.
- **Marca de la carpeta:** ya existía `_CRITERIO_FINANZAS.txt`, así que no la volví a dejar.

**Posición de caja al 2026-09-30:**

| Cuenta | Saldo | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|
| andino-5301 | 10.241.750,00 | 4.620.875,00 | 10.241.750,00 | 0,00 |
| pacifico-5302 | 15.000.000,00 | 7.000.000,00 | 15.000.000,00 | 0,00 |

La caja consolidada es 25.241.750,00 y todo lo que llegó se procesó. El informe completo está en `estado-finanzas/900000001-distribuidora-control/corridas/salida-treasury-setup.md`, y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.

**Reloj:** no creé la tarea programada, porque nadie pudo confirmarla en esta sesión sin interfaz. Se puede correr a mano con `/criterio-treasury:treasury-wake`.