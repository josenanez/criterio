# /criterio-payroll:benefits-check 

Términos vigentes; el cálculo corrió con fecha 2026-11-16. Se señala una gratificación provisionada por debajo de lo causado, y CTS y vacaciones quedan sin procesar porque su regla está por verificar.

# Las prestaciones · Ensambladora del Callao (sintética) · periodo 2026-11

**Entidad:** Ensambladora del Callao (sintética) (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `benefits-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo provisionado de una prestación es menos que lo causado (`benefit_underprovisioned`) | P05 · gratificacion: provisionado 1,000.00; lo causado desde el 2026-07-01 es 1,500.00 | 500.00 | — | — | `80-nomina/provisiones-2026-11.csv` fila 6 · `80-nomina/maestro-empleados.csv` fila 6 · `Ley 27735; DS 005-2002-TR art. 4; Ley 30334` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `80-nomina/nomina-2026-11.csv`: conceptos sin equivalencia (payroll.concepts): Bono de producción; no entran al cálculo
- `80-nomina/nomina-2026-11.csv`: P06: tienen conceptos sin equivalencia; no se comparan sus aportes ni su base de cotización
- `nomina.json`: cts: la regla (DS 001-97-TR) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: vacaciones: la regla (DL 713) está por verificar en su fuente oficial; no se calcula

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/maestro-empleados.csv`
- `80-nomina/provisiones-2026-11.csv`
- `Ley 27735; DS 005-2002-TR art. 4; Ley 30334`

La corrida quedó registrada como `2026-11-16-benefits-check-1`. El texto de arriba se guardó en `corridas/salida-benefits-check.md`.