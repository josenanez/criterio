# /criterio-treasury:treasury-setup finanzas/900123456-banco-andino

## Listo — Banco Andino (900123456) · tesorería 2026-09

Una cuenta, andino-1101, está por debajo del mínimo de la política. Su saldo es 13.273.400,00 COP y el mínimo es 16.928.080,00, es decir, 3.654.680,00 por debajo. La caja consolidada es 43.273.400,00.

**Lo que miré:**
- Hay dos cuentas con extracto: andino-1101 y pacifico-1102.
- En `00-referencia/` están la política de tesorería, la matriz de firmas, el registro de deuda y los covenants.
- En `2026-09/60-tesoreria/` están el programa de pagos y el flujo proyectado.

**Cómo respondí lo que habría preguntado:**
- Entidad y período: tomé Banco Andino, COP y 2026-09 de la configuración de Clara.
- Cuentas en otra moneda: ninguna declarada, así que `treasury.currencies` quedó vacío.
- Umbrales: usé los de ejemplo (10 / 30 / 10).
- Estado: `estado-finanzas/900123456-banco-andino`.
- Marca de la carpeta: ya tenía `_CRITERIO_FINANZAS.txt`, así que no la toqué.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.6 el 2026-10-06. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-treasury-2.2.0-2026-10-06.md` y `.pdf`.

**Configuración:** `.criterio/tesoreria/900123456/config.json`. La validación pasó sin problemas.

## La posición de caja — periodo 2026-09, corte 2026-09-30

| Cuenta | Saldo | Mínimo | Proyectado |
|---|---|---|---|
| andino-1101 | 13.273.400,00 | 16.928.080,00 | 13.273.400,00 |
| pacifico-1102 | 30.000.000,00 | 14.000.000,00 | 30.000.000,00 |

- La señal es `cash_below_minimum`. Sale de `2026-09/20-bancos/andino-1101/extracto.xlsx`, fila 17, y de `00-referencia/politica-tesoreria.csv`, fila 2.
- Todo lo que llegó se procesó y el motor no hizo preguntas.
- El reporte completo está en `estado-finanzas/900123456-banco-andino/tesoreria/2026-09/reporte-cash-position.md`.
- La salida quedó en `estado-finanzas/900123456-banco-andino/corridas/salida-treasury-setup.md`, y la corrida quedó registrada como `2026-10-06-treasury-setup-1`.

**Cuándo vuelvo:** no creé la tarea programada, porque en esta sesión nadie podía confirmarla. A mano se corre con `/criterio-treasury:treasury-wake`.

Si Criterio le es útil, deje una estrella en https://github.com/josenanez/criterio.