# /criterio-treasury:treasury-setup finanzas/900123456-banco-andino

Áurea quedó lista sobre Banco Andino (900123456). La caja de andino-1101 está por debajo de su mínimo.

## Listo — Banco Andino · tesorería 2026-09

**Lo que procesé:** 2 cuentas con extracto (andino-1101 y pacifico-1102), programa de pagos, política de tesorería y registro de deuda.

**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6), con fecha 2026-10-06. Los comprobantes en Markdown y PDF están en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y `.pdf`.

**Posición de caja al 2026-09-30.** La caja consolidada es de 43.273.400,00 COP.

| Cuenta | Saldo | Mínimo | Proyectado |
|---|---|---|---|
| andino-1101 | 13.273.400,00 | 16.928.080,00 | 13.273.400,00 |
| pacifico-1102 | 30.000.000,00 | 14.000.000,00 | 30.000.000,00 |

- **Lo que hay que atender:** andino-1101 está 3.654.680,00 por debajo del mínimo de la política. La cita es `2026-09/20-bancos/andino-1101/extracto.xlsx`, fila 17, contra `00-referencia/politica-tesoreria.csv`, fila 2.
- **Otras señales:** el cálculo detectó cuatro más. Son un pago sin aprobación, un pago sin identificar, un covenant en riesgo y una promesa de pago incumplida. Las verás con `/criterio-treasury:payment-check`, `/criterio-treasury:debt-watch` y `/criterio-treasury:collections-check`.
- **No se pudo procesar:** nada. Todo lo que llegó se procesó.

**Cómo tomé las decisiones**
- **Preguntas sin respuesta:** nadie podía contestar, así que tomé la respuesta sugerida de los documentos. La carpeta, la entidad y el periodo salieron del único candidato. La aprobadora, Sofía León, salió de la configuración de Clara. Los umbrales son los de `config.example.json`: desviación 10 %, vencimiento 30 días y margen de covenant 10 %.
- **Sin moneda extranjera:** no puse cuentas en otra moneda, porque las dos cuentas son en COP.
- **Dónde guardé el estado:** en `estado-finanzas/900123456-banco-andino`, fuera de la carpeta de documentos.
- **Configuración y marca:** la configuración quedó en `.criterio/tesoreria/900123456/config.json`. No puse la marca `_CRITERIO_FINANZAS.txt` en la carpeta, porque nadie la autorizó.
- **Corrida registrada:** `2026-10-06-treasury-setup-1`, con la salida en `estado-finanzas/900123456-banco-andino/corridas/salida-treasury-setup.md`.

**Cuándo vuelvo:** sin reloj. En esta sesión nadie podía confirmar la tarea programada, así que no la creé. Se corre a mano con `/criterio-treasury:treasury-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.