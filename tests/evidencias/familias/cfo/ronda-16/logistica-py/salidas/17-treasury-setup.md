# /criterio-treasury:treasury-setup finanzas/88845274-8-transportes-del-chaco-sinteticos

Soy Áurea. Pongo la caja, los pagos y la deuda al lado de su política, y te digo dónde no cuadran. No muevo dinero.

Respondí cada pregunta a partir de los documentos y la configuración de Clara y Tomás:
- **Carpeta:** `finanzas/88845274-8-transportes-del-chaco-sinteticos`, que es la única candidata. Ya tenía la marca de Clara y Tomás, así que no la volví a marcar.
- **Entidad y periodo:** los de Clara. Transportes del Chaco (sintéticos), RUC 88845274-8, moneda PYG, periodo 2026-09.
- **Política de tesorería:** está en `00-referencia/politica-tesoreria.csv` y trae los mínimos por cuenta, los aprobadores por monto, la tasa USD y el límite de exposición.
- **Monedas:** los dos extractos traen su columna de moneda, así que no hizo falta preguntarla.
- **Umbrales:** usé los de ejemplo (10 % de desviación contra la proyección, 30 días al vencimiento, 10 % de margen de covenant). Son configuración, no norma.
- **Estado:** `estado-finanzas/88845274-8-transportes-del-chaco-sinteticos`, el mismo de Clara y Tomás.
- **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-10-06.

## Listo — Transportes del Chaco (sintéticos) · tesorería 2026-09

**Lo que miré:** 2 cuentas con extracto · programa de pagos sí · política sí · registro de deuda sí
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · el comprobante quedó en `.criterio/terminos/aceptacion-criterio-treasury-1.8.0-2026-10-06.md` y `.pdf`

Hay una pregunta que no puedo resolver yo. El extracto de `pacifico-16302` dice USD en su columna de moneda, pero sus libros registran los mismos movimientos sin moneda. Además, su mínimo y su proyección en la política tienen la misma escala que la cuenta en PYG. Si la cuenta es en guaraníes, la moneda del extracto está mal y la señal 2 sobra. Confírmalo con quien exporta el extracto.

# La posición de caja · Transportes del Chaco (sintéticos) · periodo 2026-09

**Entidad:** Transportes del Chaco (sintéticos) (88845274-8) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-16301: saldo -82.620.000,00 PYG, bajo el mínimo de -54.096.000,00 | 28.524.000,00 | — | — | `2026-09/20-bancos/andino-16301/extracto.xlsx` fila 16 · `00-referencia/politica-tesoreria.csv` fila 2 |
| 2 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | la posición en USD equivale a 2.700.000.000.000,00 PYG, sobre el límite de 1.350.000.000.000,00 | 1.350.000.000.000,00 | — | — | `2026-09/20-bancos/pacifico-16302/extracto.xlsx` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |

## El resultado

**Caja consolidada:** 2.699.917.380.000,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-16301 | PYG | -82.620.000,00 | extracto | -54.096.000,00 | -82.620.000,00 | 0,00 |
| pacifico-16302 | USD | 360.000.000,00 | extracto | 168.000.000,00 | 360.000.000,00 | 0,00 |

| Moneda | Posición en moneda funcional | Límite |
|---|---|---|
| USD | 2.700.000.000.000,00 | 1.350.000.000.000,00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-16301/extracto.xlsx`
- `2026-09/20-bancos/pacifico-16302/extracto.xlsx`

**Cuándo vuelvo:** cuando haya pagos programados en los próximos días, cuando una obligación entre en su ventana de vencimiento y una vez por semana. No dejé reloj, porque nadie confirmó la tarea programada. A mano se corre con `/criterio-treasury:treasury-wake`.

El cálculo también encontró una tercera señal (`signatory_without_authority`), que es del programa de pagos. Sale en `/criterio-treasury:payment-check`.

La configuración quedó en `.criterio/tesoreria/88845274-8/config.json`. La corrida quedó registrada como `2026-10-06-treasury-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.