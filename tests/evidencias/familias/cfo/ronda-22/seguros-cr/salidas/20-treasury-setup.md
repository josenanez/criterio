# /criterio-treasury:treasury-setup finanzas/3101516239-aseguradora-del-pacifico-central-sintetica

Áurea quedó instalada para la entidad y calculé la primera posición de caja de 2026-09.

**Qué había en la carpeta:** dos cuentas con extracto (andino-17301 y pacifico-17302), el programa de pagos y la política de tesorería. También estaban el registro de deuda y la matriz de firmas.

**Respuestas que tomé yo, porque nadie contestaba:**
- **Entidad, periodo y moneda:** tomé la entidad, el periodo 2026-09 y la moneda CRC de la configuración de Clara.
- **Cuentas en otra moneda:** no declaré ninguna.
- **Umbrales:** usé los de ejemplo: 10 % de desviación, 30 días de vencimiento y 10 % de margen del covenant.
- **Estado:** va en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica`, fuera de la carpeta de documentos.

**Dónde quedó:**
- **Configuración:** `.criterio/tesoreria/3101516239/config.json`.
- **Términos:** quedaron aceptados a nombre de José Francisco Ñáñez, términos 1.6 (versión 2.4.2), con el comprobante en `.criterio/terminos/`.
- **Marca y reloj:** no marqué la carpeta ni creé la tarea programada, porque nadie dio el sí. Para revisar a mano: `/criterio-treasury:treasury-wake`.

**Caja consolidada al 2026-09-30:** 38.713.730,00 CRC.

| Cuenta | Saldo (CRC) | Mínimo (CRC) | Proyectado (CRC) | Desviación |
|---|---|---|---|---|
| andino-17301 | 5.713.730,00 | 1.756.865,00 | 5.713.730,00 | 0,00 % |
| pacifico-17302 | 33.000.000,00 | 15.400.000,00 | 33.000.000,00 | 0,00 % |

Las dos cuentas están por encima de su mínimo y el reporte no marca nada abierto. El reporte completo está en `estado-finanzas/…/tesoreria/2026-09/reporte-cash-position.md`. La corrida quedó registrada como `2026-10-06-treasury-setup-1`.