# /criterio-payroll:payroll-check 

Corrí `payroll-check` sobre el periodo 2026-11 de Almacenes del Pacífico (sintéticos) y dos pagos no coinciden con su norma. Los términos 1.6 ya estaban aceptados, así que no hizo falta registrar nada.

# La nómina contra la ley · Almacenes del Pacífico (sintéticos) · periodo 2026-11

**Entidad:** Almacenes del Pacífico (sintéticos) (1792345678001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `payroll-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un salario está por debajo del mínimo legal del país, en proporción a la jornada pactada (`salary_below_minimum`) | X02: salario de 450 para 40 horas semanales; el mínimo proporcional es 482 | 32.00 | — | — | `80-nomina/maestro-empleados.csv` fila 3 · `Acuerdo Ministerial MDT-2025-195 (RO Supl. 187, 18-dic-2025)` |
| 2 | Un aporte a la seguridad social no es su tasa sobre su base (`contribution_miscalculated`) | X03 · iess_patronal: se liquidaron 91.35; con la tasa del 11.15 % sobre la base de 900.00 son 100.35 | 9.00 | — | — | `80-nomina/nomina-2026-11.csv` fila 10 · `Resolución IESS C.D. 501 (total 20,60 %)` |

## El resultado

Este comando no tiene un resultado propio: lo que encontró está arriba, y cada revisión tiene su comando.

## Lo que no se pudo procesar

- `nomina.json`: decimo_tercero: la regla (Código del Trabajo art. 111) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: decimo_cuarto: la regla (Código del Trabajo art. 113) está por verificar en su fuente oficial; no se calcula
- `nomina.json`: fondos_reserva: la regla (Ley de Seguridad Social) está por verificar en su fuente oficial; no se calcula

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/maestro-empleados.csv`
- `80-nomina/nomina-2026-11.csv`
- `Acuerdo Ministerial MDT-2025-195 (RO Supl. 187, 18-dic-2025)`
- `Resolución IESS C.D. 501 (total 20,60 %)`

La corrida quedó registrada como `2026-11-16-payroll-check-1`. La salida completa está en `corridas/salida-payroll-check.md`.