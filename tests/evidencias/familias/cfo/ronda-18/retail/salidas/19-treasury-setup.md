# /criterio-treasury:treasury-setup finanzas/900765432-almacenes-caribe

## Listo — Almacenes Caribe · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto (andino-3701 y pacifico-3702). También hay programa de pagos, política de tesorería y registro de deuda.
**Términos:** José Francisco Ñáñez los aceptó para la versión 1.9.0 (términos 1.6). El comprobante en Markdown y PDF quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.9.0-2026-10-06.md` y `.pdf`.

Nadie respondió preguntas en esta sesión de prueba, así que tomé estas respuestas de los documentos:
- **Carpeta:** la única candidata, `finanzas/900765432-almacenes-caribe`.
- **Moneda funcional:** COP, tomada de la configuración de Clara.
- **Cuentas en otra moneda:** no declaré ninguna, porque el extracto trae la columna de moneda.
- **Umbrales:** los de `config.example.json`.
- **Estado:** `estado-finanzas/900765432-almacenes-caribe`.
- **Marca de la carpeta:** no la puse, porque nadie la autorizó.
- **Reloj:** sin tarea programada, porque nadie dijo que sí.

La configuración está en `.criterio/tesoreria/900765432/config.json`.

# La posición de caja · Almacenes Caribe · periodo 2026-09

**Corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Aprueba:** Sofía León

### Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | La posición en USD equivale a 96.000.000.000,00 COP, sobre el límite de 48.000.000.000,00 | 48.000.000.000,00 | `2026-09/20-bancos/pacifico-3702/extracto.xlsx` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |

### El resultado

**Caja consolidada:** 96.008.040.800,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-3701 | COP | 8.040.800,00 | extracto | 3.220.400,00 | 8.040.800,00 | 0,00 |
| pacifico-3702 | USD | 24.000.000,00 | extracto | 11.200.000,00 | 24.000.000,00 | 0,00 |

| Moneda | Posición en moneda funcional | Límite |
|---|---|---|
| USD | 96.000.000.000,00 | 48.000.000.000,00 |

Todo lo que llegó se procesó. Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

**Otras señales del cálculo:** `compute` marcó 4 señales en total. Además de la exposición en USD, hay un vencimiento cercano (`maturity_near`), un cliente sobre su cupo (`customer_over_limit`) y un contacto de cobranza fuera de horario (`contact_outside_hours`). El reporte de `cash-position` no las detalla.

**Cuándo vuelvo:** sin reloj. A mano: `/criterio-treasury:treasury-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

El reporte quedó en `estado-finanzas/900765432-almacenes-caribe/tesoreria/2026-09/reporte-cash-position.md`. La corrida quedó registrada como `2026-10-06-treasury-setup-1`.