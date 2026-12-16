# /criterio-payroll:filing-check 

Los términos están vigentes. Tomé el periodo 2026-10 (el mes anterior a la fecha de la prueba); los archivos de nómina y planilla que el reporte cita llevan 2026-06 en el nombre.

# La planilla contra la nómina · Banco Cordillera Sintético · periodo 2026-10

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `filing-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un empleado activo y con pagos no aparece en la planilla de la seguridad social (`employee_not_affiliated`) | E06: activo y con pagos en 2026-10, no aparece en la planilla de la seguridad social | 2.600.000,00 | — | — | `80-nomina/maestro-empleados.csv` fila 7 · `80-nomina/nomina-2026-06.csv` fila 38 · `80-nomina/nomina-2026-06.csv` fila 39 |
| 2 | La base que declara la planilla no es la que da la nómina (`contribution_base_wrong`) | E08: la planilla declara una base de 2,000,000.00 y la nómina da 2,400,000.00 | 400.000,00 | — | — | `90-aportes/pila-2026-06.csv` fila 7 · `80-nomina/nomina-2026-06.csv` fila 52 |
| 3 | La planilla de la seguridad social no reporta los días que dan la nómina y el maestro (`filing_mismatch`) | E07: la planilla reporta 25 días y la nómina y el maestro dan 30 | — | — | — | `90-aportes/pila-2026-06.csv` fila 6 · `80-nomina/maestro-empleados.csv` fila 8 |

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
- `90-aportes/pila-2026-06.csv`

La corrida quedó registrada como `2026-11-16-filing-check-1`.