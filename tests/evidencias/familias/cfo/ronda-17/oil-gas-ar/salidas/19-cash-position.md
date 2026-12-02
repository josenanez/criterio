# /criterio-treasury:cash-position 

Términos vigentes (versión 1.6), aceptados por José Francisco Ñáñez el 2026-10-06. Dos señales abiertas: la exposición en USD sobre su límite y la cuenta pacifico-17302 por debajo de su proyección. Qué hacer con ellas lo decide la tesorería.

# La posición de caja · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La posición en otra moneda, convertida con la tasa de la política, supera su límite (`fx_exposure_over_limit`) | la posición en USD equivale a 152.250.000.000,00 ARS, sobre el límite de 76.125.000.000,00 | 76.125.000.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `00-referencia/politica-tesoreria.csv` fila 7 |
| 2 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-17302: saldo 105.000.000,00 contra 136.500.000,00 proyectado (-23,1) | 31.500.000,00 | — | — | `2026-09/20-bancos/pacifico-17302/extracto.pdf` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.csv` fila 3 |

## El resultado

**Caja consolidada:** 152.266.717.750,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-17301 | ARS | 16.717.750,00 | extracto | 4.858.875,00 | 16.717.750,00 | 0,00 |
| pacifico-17302 | USD | 105.000.000,00 | extracto | 49.000.000,00 | 136.500.000,00 | -23,08 |

| Moneda | Posición en moneda funcional | Límite |
|---|---|---|
| USD | 152.250.000.000,00 | 76.125.000.000,00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/pacifico-17302/extracto.pdf`
- `2026-09/60-tesoreria/flujo-proyectado.csv`

La corrida quedó registrada como `2026-10-06-cash-position-1`.