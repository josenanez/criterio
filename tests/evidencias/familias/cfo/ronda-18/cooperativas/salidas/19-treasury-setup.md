# /criterio-treasury:treasury-setup finanzas/1790012345001-cooperativa-sierra-alta

## Listo: Cooperativa Sierra Alta, tesorería 2026-09

**Lo que miré:** 1 cuenta con extracto (`andino-2301`). `pacifico-2302` no trae extracto. Hay programa de pagos, política de tesorería y registro de deuda.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6), con fecha 2026-10-06. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y `.pdf`.

**Respuestas que tomé yo, porque nadie contestaba:**
- **Entidad, moneda y estado:** salen de la configuración de Clara: Ecuador, USD, `estado-finanzas/1790012345001-cooperativa-sierra-alta`.
- **Otras monedas:** no hay cuentas en otra moneda.
- **Umbrales:** los de `config.example.json`: 10 % de desviación, 30 días de vencimiento y 10 % de margen del covenant.
- **Marca `_CRITERIO_FINANZAS.txt`:** no la creé, porque nadie la autorizó.
- **Reloj (tarea diaria):** no lo creé, porque nadie lo confirmó. Se corre a mano con `/criterio-treasury:treasury-wake`.

**Dónde quedó la configuración:** `.criterio/tesoreria/1790012345001-cooperativa-sierra-alta/config.json`.

### La posición de caja (reporte del motor)

**Caja consolidada:** 6,560.00 USD.

| Cuenta | Saldo | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|
| andino-2301 | 6,560.00 | 2,280.00 | 8,528.00 | -23.08 |

- **Lo que hay que atender:** `andino-2301` quedó 1,968.00 por debajo de su proyección (-23.1 %). Eso supera el umbral de 10 %. Las citas son `extracto.pdf` fila 17 y `flujo-proyectado.xlsx` fila 2.
- **Lo que no se pudo procesar:** `pacifico-2302`, porque no está el extracto. La caja consolidada solo suma `andino-2301`.
- **Otras señales:** `compute` detectó 5 señales en total. Las otras cuatro son un firmante sin autoridad, un pago aplicado dos veces, un vencimiento cercano y una factura vencida sin gestión. No las desarrollé aquí porque el reporte de este comando es solo el de caja.
- **Preguntas que hizo el motor:** ninguna.

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. Por ahora sin reloj.

**Archivos que dejé:**
- `estado-finanzas/1790012345001-cooperativa-sierra-alta/tesoreria/2026-09/reporte-cash-position.md`
- `estado-finanzas/1790012345001-cooperativa-sierra-alta/corridas/salida-treasury-setup.md`
- La corrida registrada como `2026-10-06-treasury-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.