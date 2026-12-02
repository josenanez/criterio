# /criterio-treasury:cash-position 

Términos vigentes (versión 1.6, ya aceptados). Posición de caja de 2026-09: una cuenta bajo su mínimo y una exposición en USD sobre su límite. Los saldos en USD parecen de una magnitud atípica, así que conviene revisar la unidad del extracto.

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

La corrida quedó registrada con el id `2026-10-06-cash-position-1`. La salida completa está en `corridas/salida-cash-position.md`, dentro de la carpeta de estado de la entidad.