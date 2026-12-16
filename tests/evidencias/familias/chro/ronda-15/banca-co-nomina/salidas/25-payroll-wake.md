# /criterio-payroll:payroll-wake 

Tocaba `payroll-scan` (documentos nuevos o la revisión semanal). No había peticiones abiertas y los términos estaban vigentes. Corrió sobre el periodo 2026-06 y encontró 9 señales.

Había una petición del argumento que no pude cumplir. Pedía registrar la aceptación de los términos a nombre de José Francisco Ñáñez. No lo hice porque `terminos` ya devolvía `vigente: true`, con la versión 2.0.2 aceptada. El flujo solo pide la aceptación cuando no está vigente.

## Qué cambió en la nómina · Banco Cordillera Sintético · periodo 2026-06

**Fecha de corte:** 2026-11-16 · **Agente:** Mercedes 2.0.2 · **Comando:** `payroll-scan`

### Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `paid_after_termination` | E04: retirado el 2026-05-31, recibió 2,729,095.00 en la nómina de 2026-06 | 2.729.095,00 | `maestro-empleados.csv` fila 5 · `nomina-2026-06.csv` filas 23-25 |
| 2 | `employee_not_affiliated` | E06: activo y con pagos, no aparece en la planilla de la seguridad social | 2.600.000,00 | `maestro-empleados.csv` fila 7 · `nomina-2026-06.csv` filas 38-39 |
| 3 | `salary_below_minimum` | E02: salario de 1,700,000 para 44 horas semanales; el mínimo proporcional es 1,750,905 | 50.905,00 | `maestro-empleados.csv` fila 3 · Decreto 1469 de 2025; Decreto 0159 de 2026 |
| 4 | `benefit_paid_late` | E10 · prima: la fecha límite era el 2026-06-30 y se pagó el 2026-07-03 (139 días en la columna del motor) | — | `nomina-2026-06.csv` fila 73 · CST art. 306 |
| 5 | `contribution_base_wrong` | E08: la planilla declara una base de 2,000,000.00 y la nómina da 2,400,000.00 | 400.000,00 | `pila-2026-06.csv` fila 7 · `nomina-2026-06.csv` fila 52 |
| 6 | `duplicate_payment` | E05 · Bonificación por desempeño: el mismo pago de 300,000.00 aparece dos veces | 300.000,00 | `nomina-2026-06.csv` filas 30-31 |
| 7 | `contribution_miscalculated` | E03 · salud_empleado: se liquidaron 90,000.00; con la tasa del 4 % sobre 2,500,000.00 son 100,000.00 | 10.000,00 | `nomina-2026-06.csv` fila 18 · Ley 100 de 1993 art. 204 |
| 8 | `filing_mismatch` | E07: la planilla reporta 25 días y la nómina y el maestro dan 30 | — | `pila-2026-06.csv` fila 6 · `maestro-empleados.csv` fila 8 |
| 9 | `overtime_over_limit` | E09 · semana 2026-25: 15 horas extra (tope 12), con un día de 3 (tope 2) | — | `novedades-tiempo.csv` filas 2-5 · Ley 50 de 1990 art. 22 |

### Lo que no se pudo procesar
- **Concepto sin equivalencia:** "Bonificación por desempeño" queda fuera del cálculo. Por eso no se comparan los aportes ni la base de E05. Hay que confirmarlo con `/criterio-payroll:payroll-setup`.
- **Exoneración:** falta decir si la entidad está exonerada de los aportes a salud, SENA e ICBF (E.T. art. 114-1). Esos aportes no se comparan.
- **Reglas por verificar:** cesantías, intereses de cesantías y vacaciones no se calculan, porque el motor aún no las tiene verificadas en su fuente oficial.

Hay un detalle en el inventario. Dos fotos de candidatos (`foto.jpg`) quedaron como ilegibles por su formato. No afectan la nómina.

Registré las dos corridas, `payroll-scan` y `payroll-wake`. El reporte completo y lo mostrado quedaron en `estado-talento/901555123-banco-cordillera-sintetico/corridas/`.