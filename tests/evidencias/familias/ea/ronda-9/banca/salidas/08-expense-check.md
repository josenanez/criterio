# /criterio-assistant:expense-check 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.9.0), así que no hizo falta registrar la aceptación de nuevo.

# Los gastos de viaje · Banco Andino · al 2026-10-26 · oficina de Presidencia

Hay dos gastos para atender: uno pasa el tope de la política y otro no tiene soporte.

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Pasa el tope de la política (`expense_over_policy`) | G-04 · Alojamiento: 265,00 pasa el tope de 200,00 | 65,00 | `30-viajes/gastos.csv` fila 5 |
| 2 | Sin soporte (`expense_without_receipt`) | G-05 · Alimentación: no tiene soporte | 52,00 | `30-viajes/gastos.csv` fila 6 |

## El resultado

| Gasto | Fecha | Concepto | Valor | Tope | Soporte |
|---|---|---|---|---|---|
| G-01 | 2026-10-12 | Alojamiento | 180,00 | 200,00 | G-01.pdf |
| G-02 | 2026-10-12 | Alimentación | 45,00 | 60,00 | G-02.pdf |
| G-03 | 2026-10-13 | Transporte | 38,00 | — | G-03.pdf |
| G-04 | 2026-10-13 | Alojamiento | 265,00 | 200,00 | G-04.pdf |
| G-05 | 2026-10-14 | Alimentación | 52,00 | 60,00 | — |

No se publica en Rostrum, según la configuración.

**Lo que no se pudo procesar:** `90-borradores/LEEME.txt` no tiene «BORRADOR» en el nombre.

**Preguntas que hizo:** ninguna en esta corrida.

**Fuente:** `30-viajes/gastos.csv`

La salida quedó en `estado-direccion/presidencia/corridas/salida-expense-check.md`. La corrida quedó registrada como `2026-10-26-expense-check-1`.