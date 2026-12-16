# /criterio-payroll:payroll-check 

Revisé el periodo 2026-06, el único con nómina en la carpeta. Los términos están vigentes, así que no hizo falta registrar una aceptación. El motor encontró cuatro señales de este comando y seis puntos que no pudo procesar.

# La nómina contra la ley · Banco Cordillera Sintético · periodo 2026-06

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `paid_after_termination` | E04: retirado el 2026-05-31, recibió 2,729,095.00 en la nómina de 2026-06 | 2.729.095,00 | `maestro-empleados.csv` fila 5 · `nomina-2026-06.csv` filas 23, 24 y 25 |
| 2 | `salary_below_minimum` | E02: salario de 1,700,000 para 44 horas semanales; el mínimo proporcional es 1,750,905 | 50.905,00 | `maestro-empleados.csv` fila 3 · Decreto 1469 de 2025; Decreto 0159 de 2026 |
| 3 | `duplicate_payment` | E05, Bonificación por desempeño: el mismo pago de 300,000.00 aparece dos veces | 300.000,00 | `nomina-2026-06.csv` filas 30 y 31 |
| 4 | `contribution_miscalculated` | E03, salud_empleado: se liquidaron 90,000.00; el 4 % sobre la base de 2,500,000.00 son 100,000.00 | 10.000,00 | `nomina-2026-06.csv` fila 18 · Ley 100 de 1993 art. 204, modificado por la Ley 1122 de 2007 art. 10 |

## Lo que no se pudo procesar

- **Concepto sin equivalencia:** "Bonificación por desempeño" no entra al cálculo. Por eso no se comparan los aportes ni la base de cotización de E05.
- **Exoneración sin definir:** falta decir en la configuración si la entidad está exonerada de salud, SENA e ICBF (E.T. art. 114-1). Esos aportes no se comparan.
- **Reglas por verificar:** cesantías, intereses de cesantías y vacaciones no se calculan. Sus reglas aún no están verificadas en su fuente oficial.

La corrida quedó registrada como `2026-11-16-payroll-check-1`. El texto completo está en `estado-talento/901555123-banco-cordillera-sintetico/corridas/salida-payroll-check.md`.