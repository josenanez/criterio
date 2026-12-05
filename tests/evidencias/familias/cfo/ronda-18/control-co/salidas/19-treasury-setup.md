# /criterio-treasury:treasury-setup finanzas/900000001-distribuidora-control

## Listo: Distribuidora Control (900000001), tesorería 2026-09

**Lo que miré:**
- 2 cuentas con extracto: andino-5301 y pacifico-5302.
- Hay programa de pagos, flujo proyectado, política de tesorería y registro de deuda.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6). El comprobante en Markdown y PDF quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.*`.

**Respuestas por omisión** (la sesión no tenía interfaz). Las dije en una línea, como pedía la prueba:
- **Carpeta, entidad, moneda, periodo y estado:** los tomé de la configuración de Clara. La moneda es COP y el estado queda en `estado-finanzas/900000001-distribuidora-control`.
- **Cuentas en otra moneda:** ninguna. Los extractos traen la columna de moneda.
- **Umbrales:** 10 %, 30 días y 10 %, los de `config.example.json`.
- **Marca de la carpeta:** no la puse, porque nadie la autorizó.
- **Reloj diario:** no lo creé, porque tampoco hubo un sí. A mano se corre con `/criterio-treasury:treasury-wake`.

### La posición de caja al 2026-09-30

**Caja consolidada:** 25.241.750,00

| Cuenta | Moneda | Saldo | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|
| andino-5301 | COP | 10.241.750,00 | 4.620.875,00 | 10.241.750,00 | 0,00 |
| pacifico-5302 | COP | 15.000.000,00 | 7.000.000,00 | 15.000.000,00 | 0,00 |

El motor no encontró señales abiertas en este comando, y todo lo que llegó se procesó.

La configuración quedó en `.criterio/tesoreria/900000001-distribuidora-control/config.json`. La salida de esta corrida quedó en `estado-finanzas/900000001-distribuidora-control/corridas/salida-treasury-setup.md`, y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.