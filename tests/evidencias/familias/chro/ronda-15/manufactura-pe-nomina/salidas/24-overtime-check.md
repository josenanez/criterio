# /criterio-payroll:overtime-check 

Términos vigentes (versión 1.6). No indicaste periodo, así que usé 2026-10, el mes anterior a la fecha de la prueba (2026-11-16).

# Las horas extra · Ensambladora del Callao (sintética) · periodo 2026-10

**Entidad:** Ensambladora del Callao (sintética) (20608765432) · **Fecha de corte:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Hora extra pagada por debajo de su recargo (`overtime_rate_wrong`) | P04 · Horas extras 25%: 10 horas pagadas a 11.00. Con el recargo del 25 % sobre la hora de 10.00 son 12.50 cada una. | 15.00 | `80-nomina/nomina-2026-11.csv` fila 14 · `DS 007-2002-TR arts. 8 y 10` |

## El resultado

Este comando no tiene un resultado propio. Lo que encontró está arriba.

## Lo que no se pudo procesar

- `80-nomina/nomina-2026-11.csv`: el concepto «Bono de producción» no tiene equivalencia, así que no entra al cálculo.
- `80-nomina/nomina-2026-11.csv`: P06 tiene conceptos sin equivalencia, así que no se comparan sus aportes ni su base de cotización.
- `nomina.json`: la regla de CTS (DS 001-97-TR) está por verificar en su fuente oficial, así que no se calcula.
- `nomina.json`: la regla de vacaciones (DL 713) está por verificar en su fuente oficial, así que no se calcula.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/nomina-2026-11.csv`
- `DS 007-2002-TR arts. 8 y 10`

La corrida quedó registrada como `2026-11-16-overtime-check-1`. La salida completa está en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-overtime-check.md`.