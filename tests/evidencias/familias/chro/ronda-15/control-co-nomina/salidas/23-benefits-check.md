# /criterio-payroll:benefits-check 

Los términos vigentes ya estaban aceptados, así que no registré ninguna aceptación. En 2026-11, 11 empleados tienen la prima provisionada por debajo de lo causado, y 3 reglas (cesantías, intereses y vacaciones) quedaron sin procesar.

# Las prestaciones · Cooperativa Control Sintética · periodo 2026-11

**Entidad:** Cooperativa Control Sintética (900777888) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `benefits-check`

## Lo que hay que atender

Las 11 señales son de tipo `benefit_underprovisioned`: la prima está provisionada en 0.00 y lo causado desde el 2026-07-01 es mayor.

| # | Empleado | Causado de prima | Cita |
|---|---|---|---|
| 1 | E11 | 8.333.333,33 | `provisiones-2026-06.csv` fila 12 · `maestro-empleados.csv` fila 12 · CST art. 306 (Ley 1788 de 2016) |
| 2 | E01 | 1.353.789,58 | `provisiones-2026-06.csv` fila 2 · `maestro-empleados.csv` fila 2 · CST art. 306 |
| 3 | E06 | 1.187.122,92 | `provisiones-2026-06.csv` fila 7 · `maestro-empleados.csv` fila 7 · CST art. 306 |
| 4 | E03 | 1.145.456,25 | `provisiones-2026-06.csv` fila 4 · `maestro-empleados.csv` fila 4 · CST art. 306 |
| 5 | E08 | 1.103.789,58 | `provisiones-2026-06.csv` fila 9 · `maestro-empleados.csv` fila 9 · CST art. 306 |
| 6 | E09 | 1.062.122,92 | `provisiones-2026-06.csv` fila 10 · `maestro-empleados.csv` fila 10 · CST art. 306 |
| 7 | E05 | 1.020.456,25 | `provisiones-2026-06.csv` fila 6 · `maestro-empleados.csv` fila 6 · CST art. 306 |
| 8 | E07 | 978.789,58 | `provisiones-2026-06.csv` fila 8 · `maestro-empleados.csv` fila 8 · CST art. 306 |
| 9 | E04 | 937.122,92 | `provisiones-2026-06.csv` fila 5 · `maestro-empleados.csv` fila 5 · CST art. 306 |
| 10 | E10 | 895.456,25 | `provisiones-2026-06.csv` fila 11 · `maestro-empleados.csv` fila 11 · CST art. 306 |
| 11 | E02 | 853.789,58 | `provisiones-2026-06.csv` fila 3 · `maestro-empleados.csv` fila 3 · CST art. 306 |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `80-nomina/nomina-2026-06.csv`: conceptos sin equivalencia (payroll.concepts): Bonificación por desempeño; no entran al cálculo.
- `80-nomina/nomina-2026-06.csv`: E05 tiene conceptos sin equivalencia; no se comparan sus aportes ni su base de cotización.
- `config`: falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF (payroll.exonerated, E.T. art. 114-1); esos aportes no se comparan.
- `nomina.json`: cesantías (CST art. 249; Ley 50 de 1990 art. 99), por verificar en su fuente oficial; no se calcula.
- `nomina.json`: intereses de cesantías (Ley 52 de 1975), por verificar en su fuente oficial; no se calcula.
- `nomina.json`: vacaciones (CST art. 186), por verificar en su fuente oficial; no se calcula.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/maestro-empleados.csv`
- `80-nomina/provisiones-2026-06.csv`
- CST art. 306 (Ley 1788 de 2016)

La salida quedó en `estado-talento/900777888-cooperativa-control-sintetica/corridas/salida-benefits-check.md` y la corrida quedó registrada como `2026-11-16-benefits-check-1`.

Dejé el reporte del motor en `<estado>/nomina/2026-11/reporte-benefits-check.md`. Este resumen reorganiza las 11 filas en una tabla más corta, pero las cifras y las citas son las del motor. El archivo guardado en `corridas/` trae el reporte tal cual lo escribió el motor.