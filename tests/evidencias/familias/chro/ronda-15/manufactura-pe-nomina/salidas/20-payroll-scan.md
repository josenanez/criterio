# /criterio-payroll:payroll-scan 

Apareció un concepto sin equivalencia en la nómina (Bono de producción). Queda fuera del cálculo hasta confirmarlo con `/criterio-payroll:payroll-setup`. Hay cinco señales nuevas.

# Qué cambió en la nómina · Ensambladora del Callao (sintética) · periodo 2026-11

**Entidad:** Ensambladora del Callao (sintética) (20608765432) · **Fecha de corte:** 2026-11-16 · **Agente:** Mercedes 2.0.2 · **Comando:** `payroll-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `benefit_underprovisioned` | P05 · gratificación: provisionado 1,000.00; lo causado desde el 2026-07-01 es 1,500.00 | 500.00 | `provisiones-2026-11.csv` fila 6 · `maestro-empleados.csv` fila 6 · Ley 27735; DS 005-2002-TR art. 4; Ley 30334 |
| 2 | `duplicate_payment` | P06 · Bono de producción: el mismo pago de 150.00 aparece dos veces | 150.00 | `nomina-2026-11.csv` filas 23 y 24 |
| 3 | `contribution_miscalculated` | P03 · EsSalud: se liquidaron 200.00; al 9 % sobre la base de 2,500.00 son 225.00 | 25.00 | `nomina-2026-11.csv` fila 12 · Ley 26790 art. 6 |
| 4 | `overtime_rate_wrong` | P04 · Horas extras 25 %: 10 horas pagadas a 11.00; con el recargo sobre la hora de 10.00 son 12.50 cada una | 15.00 | `nomina-2026-11.csv` fila 14 · DS 007-2002-TR arts. 8 y 10 |
| 5 | `filing_mismatch` | P07: la planilla reporta 20 días y la nómina y el maestro dan 30 | — | `plame-2026-11.csv` fila 8 · `maestro-empleados.csv` fila 8 |

## Lo que no se pudo procesar

- Bono de producción no tiene equivalencia, así que no entra al cálculo.
- De P06 no se comparan los aportes ni la base de cotización, porque tiene conceptos sin equivalencia.
- CTS (DS 001-97-TR): la regla está por verificar en su fuente oficial, así que no se calcula.
- Vacaciones (DL 713): la regla está por verificar en su fuente oficial, así que no se calcula.

**Preguntas que hizo el agente:** ninguna.

El reporte completo está en `estado-talento/20608765432-ensambladora-del-callao-sintetica/nomina/2026-11/reporte-payroll-scan.md`. La corrida quedó registrada como `2026-11-16-payroll-scan-1` con 5 hallazgos.

Los términos ya estaban vigentes (aceptados en la versión 2.0.2), así que no registré ninguna aceptación nueva. Mi versión guardada del reporte (`salida-payroll-scan.md`) es la completa del motor más la línea inicial. Lo de arriba es un resumen en una sola tabla.