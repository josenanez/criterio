# /criterio-payroll:payroll-scan 

Los términos están vigentes (versión 1.6). El inventario trae 69 documentos nuevos, ninguno cambiado ni borrado; dos fotos (`.jpg`) no se pueden leer. Apareció un concepto sin equivalencia, «Bonificación por desempeño»: queda fuera del cálculo hasta confirmarlo con `/criterio-payroll:payroll-setup`.

# Qué cambió en la nómina · Banco Cordillera Sintético · periodo 2026-06

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Alguien recibió pagos después de su retiro, o sin estar en el maestro de empleados (`paid_after_termination`) | E04: retirado el 2026-05-31, recibió 2,729,095.00 en la nómina de 2026-06 | 2.729.095,00 | — | — | `80-nomina/maestro-empleados.csv` fila 5 · `80-nomina/nomina-2026-06.csv` fila 23 · `80-nomina/nomina-2026-06.csv` fila 24 · `80-nomina/nomina-2026-06.csv` fila 25 |
| 2 | Un empleado activo y con pagos no aparece en la planilla de la seguridad social (`employee_not_affiliated`) | E06: activo y con pagos en 2026-06, no aparece en la planilla de la seguridad social | 2.600.000,00 | — | — | `80-nomina/maestro-empleados.csv` fila 7 · `80-nomina/nomina-2026-06.csv` fila 38 · `80-nomina/nomina-2026-06.csv` fila 39 |
| 3 | Un salario está por debajo del mínimo legal del país, en proporción a la jornada pactada (`salary_below_minimum`) | E02: salario de 1,700,000 para 44 horas semanales; el mínimo proporcional es 1,750,905 | 50.905,00 | — | — | `80-nomina/maestro-empleados.csv` fila 3 · `Decreto 1469 de 2025; Decreto 0159 de 2026 (transitorio, mismo valor)` |
| 4 | Una prestación no se pagó, o se pagó después de su fecha límite (`benefit_paid_late`) | E10 · prima: la fecha límite era el 2026-06-30 y se pagó el 2026-07-03 | — | — | 139 | `80-nomina/nomina-2026-06.csv` fila 73 · `CST art. 306 (Ley 1788 de 2016)` |
| 5 | La base que declara la planilla no es la que da la nómina (`contribution_base_wrong`) | E08: la planilla declara una base de 2,000,000.00 y la nómina da 2,400,000.00 | 400.000,00 | — | — | `90-aportes/pila-2026-06.csv` fila 7 · `80-nomina/nomina-2026-06.csv` fila 52 |
| 6 | El mismo pago aparece dos veces en el periodo (`duplicate_payment`) | E05 · Bonificación por desempeño: el mismo pago de 300,000.00 aparece dos veces en el periodo | 300.000,00 | — | — | `80-nomina/nomina-2026-06.csv` fila 30 · `80-nomina/nomina-2026-06.csv` fila 31 |
| 7 | Un aporte a la seguridad social no es su tasa sobre su base (`contribution_miscalculated`) | E03 · salud_empleado: se liquidaron 90,000.00; con la tasa del 4 % sobre la base de 2,500,000.00 son 100,000.00 | 10.000,00 | — | — | `80-nomina/nomina-2026-06.csv` fila 18 · `Ley 100 de 1993 art. 204, modificado por la Ley 1122 de 2007 art. 10 (12,5 %: 8,5 % empleador, 4 % trabajador)` |
| 8 | La planilla de la seguridad social no reporta los días que dan la nómina y el maestro (`filing_mismatch`) | E07: la planilla reporta 25 días y la nómina y el maestro dan 30 | — | — | — | `90-aportes/pila-2026-06.csv` fila 6 · `80-nomina/maestro-empleados.csv` fila 8 |
| 9 | Las horas extra de una semana o de un día pasan su tope legal o de la política (`overtime_over_limit`) | E09 · semana 2026-25: 15 horas extra (tope 12), con un día de 3 (tope 2) | — | — | — | `80-nomina/novedades-tiempo.csv` fila 2 · `80-nomina/novedades-tiempo.csv` fila 3 · `80-nomina/novedades-tiempo.csv` fila 4 · `80-nomina/novedades-tiempo.csv` fila 5 · `Ley 50 de 1990 art. 22, modificado por la Ley 2466 de 2025 art. 13` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `80-nomina/nomina-2026-06.csv`: conceptos sin equivalencia (payroll.concepts): Bonificación por desempeño; no entran al cálculo
- `80-nomina/nomina-2026-06.csv`: E05: tienen conceptos sin equivalencia; no se comparan sus aportes ni su base de cotización
- `config`: falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF (payroll.exonerated, E.T. art. 114-1): esos aportes no se comparan
- `nomina.json`: cesantias: la regla (CST art. 249; Ley 50 de 1990 art. 99) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: intereses_cesantias: la regla (Ley 52 de 1975) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: vacaciones: la regla (CST art. 186) está por verificar en su fuente oficial; no se calcula

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/maestro-empleados.csv`
- `80-nomina/nomina-2026-06.csv`
- `80-nomina/novedades-tiempo.csv`
- `90-aportes/pila-2026-06.csv`
- `CST art. 306 (Ley 1788 de 2016)`
- `Decreto 1469 de 2025; Decreto 0159 de 2026 (transitorio, mismo valor)`
- `Ley 100 de 1993 art. 204, modificado por la Ley 1122 de 2007 art. 10 (12,5 %: 8,5 % empleador, 4 % trabajador)`
- `Ley 50 de 1990 art. 22, modificado por la Ley 2466 de 2025 art. 13`

La corrida quedó registrada como `2026-11-16-payroll-scan-1` con 9 hallazgos.