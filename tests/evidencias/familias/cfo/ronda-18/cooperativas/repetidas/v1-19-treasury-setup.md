# /criterio-treasury:treasury-setup finanzas/1790012345001-cooperativa-sierra-alta

## Listo — Cooperativa Sierra Alta · tesorería 2026-09

**Lo que miré:** 2 cuentas en la configuración (andino-2301 y pacifico-2302), pero solo andino-2301 tiene extracto. El programa de pagos, la política y el registro de deuda están.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6) el 2026-10-06. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y en `.pdf`.

**Respuestas que tomé por omisión** (la sesión no tiene interfaz):
- **Carpeta, entidad y aprobadora:** las de Clara, es decir USD y Sofía León.
- **Otras monedas:** ninguna cuenta en otra moneda, porque los extractos no traen moneda extranjera.
- **Umbrales:** los del ejemplo: 10 % de desviación, 30 días de vencimiento y 10 % de margen del covenant.
- **Estado:** `estado-finanzas/1790012345001-cooperativa-sierra-alta`.
- **Marca:** `_CRITERIO_FINANZAS.txt` en la raíz de la carpeta de la entidad.

La configuración quedó en `.criterio/tesoreria/1790012345001/config.json`.

### Posición de caja

- **Caja consolidada:** 6,560.00.
- **andino-2301 (USD):** saldo 6,560.00 según el extracto, mínimo 2,280.00 y proyectado 8,528.00. La desviación es -23.08 %, por encima del umbral, y genera la señal `cash_vs_forecast` por 1,968.00.
- **No se pudo procesar:** pacifico-2302 no tiene extracto, así que no entró en la caja consolidada.

El motor calculó 4 señales más, 5 en total:
- un firmante sin autoridad;
- un pago aplicado dos veces;
- un vencimiento cercano;
- una cartera vencida sin gestión.

Quedan en `estado-finanzas/1790012345001-cooperativa-sierra-alta/tesoreria/2026-09/resultados.json`. Se detallan con `/criterio-treasury:payment-check`, `collections-check` y `debt-watch`.

El reporte completo está en `estado-finanzas/1790012345001-cooperativa-sierra-alta/tesoreria/2026-09/reporte-cash-position.md`. La corrida quedó registrada como `2026-10-06-treasury-setup-1`.

**Cuándo vuelvo:** sin reloj. La tarea programada pide un sí explícito y nadie pudo darlo en esta sesión. A mano se corre con `/criterio-treasury:treasury-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.