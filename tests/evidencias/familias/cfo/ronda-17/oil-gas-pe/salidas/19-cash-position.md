# /criterio-treasury:cash-position 

Los términos de la versión 1.6 ya estaban vigentes (aceptados en la 1.8.0), así que no hubo que registrar de nuevo la aceptación de José Francisco Ñáñez. Usé el periodo 2026-09, porque el argumento no traía ninguno, y la fecha de prueba 2026-10-06.

# La posición de caja · Gas Natural del Cusco (sintética) · periodo 2026-09

**Entidad:** Gas Natural del Cusco (sintética) (20770000018) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo de una cuenta o de la caja consolidada queda por debajo del mínimo que fija la política (`cash_below_minimum`) | andino-17901: saldo 14,249.00 PEN, bajo el mínimo de 22,098.80 | 7,849.80 | — | — | `2026-09/20-bancos/andino-17901/extracto.xlsx` fila 16 · `00-referencia/politica-tesoreria.csv` fila 2 |

## El resultado

**Caja consolidada:** 164,249.00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-17901 | PEN | 14,249.00 | extracto | 22,098.80 | 14,249.00 | 0.00 |
| pacifico-17902 | PEN | 150,000.00 | extracto | 70,000.00 | 150,000.00 | 0.00 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-referencia/politica-tesoreria.csv`
- `2026-09/20-bancos/andino-17901/extracto.xlsx`

La salida quedó en `estado-finanzas/20770000018/corridas/salida-cash-position.md`. La corrida quedó registrada como `2026-10-06-cash-position-1`.