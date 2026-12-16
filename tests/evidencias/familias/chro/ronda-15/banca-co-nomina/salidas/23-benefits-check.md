# /criterio-payroll:benefits-check 

Los términos ya estaban vigentes, así que no hizo falta registrar la aceptación. Corrí `compute` y `reporte` para 2026-11 con `--today 2026-11-16`.

Diez empleados (E01 a E03 y E05 a E11) tienen la prima del semestre sin provisionar. Cada uno figura con 0.00 provisionado frente a lo causado desde el 2026-07-01. El más alto es E11, con 8.333.333,33. La norma citada es CST art. 306.

Cesantías, intereses de cesantías y vacaciones quedan sin procesar porque su regla está por verificar en la fuente oficial. Tampoco se comparan los aportes de E05, por conceptos sin equivalencia, ni los de salud, SENA e ICBF, porque falta decir si la entidad está exonerada. El reporte no trae ningún pago de prestación para comparar con su fecha límite.

La salida completa quedó en `estado-talento/901555123-banco-cordillera-sintetico/corridas/salida-benefits-check.md`. La corrida quedó registrada como `2026-11-16-benefits-check-1`.