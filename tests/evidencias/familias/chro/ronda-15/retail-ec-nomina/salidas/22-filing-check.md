# /criterio-payroll:filing-check 

Sin pregunta que responder: tomé el periodo 2026-10 (el mes anterior a la fecha de la prueba, 2026-11-16). Los términos ya estaban vigentes (versión 1.6), así que no registré ninguna aceptación nueva.

# La planilla contra la nómina · Almacenes del Pacífico (sintéticos) · periodo 2026-10

**Entidad:** Almacenes del Pacífico (sintéticos) (1792345678001) · **Fecha de corte:** 2026-11-16 · **Agente:** Mercedes, versión 2.0.2 · **Comando:** `filing-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Un empleado activo y con pagos no aparece en la planilla de la seguridad social (`employee_not_affiliated`) | X06: activo y con pagos en 2026-10, no aparece en la planilla | 700.00 | `80-nomina/maestro-empleados.csv` fila 7 · `80-nomina/nomina-2026-11.csv` filas 19 y 20 |

## El resultado

Este comando no tiene un resultado propio. Lo que encontró está arriba.

## Lo que no se pudo procesar

- Décimo tercero (Código del Trabajo art. 111): la regla está por verificar en su fuente oficial, así que no se calcula.
- Décimo cuarto (Código del Trabajo art. 113): la regla está por verificar en su fuente oficial, así que no se calcula.
- Fondos de reserva (Ley de Seguridad Social): la regla está por verificar en su fuente oficial, así que no se calcula.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `80-nomina/maestro-empleados.csv`
- `80-nomina/nomina-2026-11.csv`

La corrida quedó registrada como `2026-11-16-filing-check-1`. La salida completa está en `estado-talento/1792345678001-almacenes-del-pacifico-sinteticos/corridas/salida-filing-check.md`.