# /criterio-treasury:treasury-setup finanzas/1790012345001-cooperativa-sierra-alta

## Listo — Cooperativa Sierra Alta (1790012345001) · tesorería 2026-09

Áurea quedó instalada y la primera posición de caja salió. En esta sesión no hubo a quién preguntar, así que tomé las respuestas de los documentos y de la configuración de Clara.

**Lo que miré:** 1 cuenta con extracto (andino-2301). A pacifico-2302 le falta el extracto. Tiene programa de pagos, política de tesorería y registro de deuda.

**Lo que fijé:**
- **Entidad:** tomé nombre, moneda (USD) y aprobadora (Sofía León) de la configuración de Clara.
- **Cuentas en otra moneda:** ninguna.
- **Umbrales:** 10 de desviación contra la proyección, 30 días de vencimiento y 10 de margen del covenant (los de `config.example.json`).
- **Estado:** `estado-finanzas/1790012345001-cooperativa-sierra-alta`, el mismo de Clara.

**Términos:** José Francisco Ñáñez los aceptó el 2026-10-06 para la versión 1.9.0 (términos 1.6). El comprobante en Markdown y PDF está en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.*`.

No marqué la carpeta con `_CRITERIO_FINANZAS.txt`, porque nadie lo autorizó.

La configuración quedó en `.criterio/tesoreria/1790012345001/config.json`.

### La posición de caja

El motor detectó 5 señales. El reporte de cash-position muestra la de caja contra proyección.

**Caja consolidada:** 6,560.00 USD

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-2301 | USD | 6,560.00 | extracto | 2,280.00 | 8,528.00 | -23.08 |

- **Señal:** andino-2301 se aparta de su proyección más del umbral. Tiene 6,560.00 contra 8,528.00 proyectado, una diferencia de 1,968.00. Fuentes: `2026-09/20-bancos/andino-2301/extracto.pdf` fila 17 y `2026-09/60-tesoreria/flujo-proyectado.xlsx` fila 2.
- **No se pudo procesar:** `2026-09/20-bancos/pacifico-2302`, porque no está el extracto. Por eso la caja consolidada solo cuenta andino-2301.

El reporte completo está en `estado-finanzas/1790012345001-cooperativa-sierra-alta/tesoreria/2026-09/reporte-cash-position.md`.

**Cuándo vuelvo:** sin reloj. Nadie confirmó la tarea programada en esta sesión. A mano se corre con `/criterio-treasury:treasury-wake`.

La corrida quedó registrada como `2026-10-06-treasury-setup-1`, con 5 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.