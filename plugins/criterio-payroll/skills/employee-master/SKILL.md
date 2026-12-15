---
name: employee-master
description: "El maestro de empleados: el salario, la jornada, el ingreso, el retiro y el sistema de pensión de cada persona. Úsalo al revisar la nómina contra el mínimo, los pagos a retirados y los repetidos. Employee master, salary, hire and termination dates."
---

# El maestro de empleados

`80-nomina/maestro.*`: una fila por empleado, con su identificador, su salario y, si los hay, su jornada semanal, su fecha de ingreso, su fecha de retiro, su sistema de pensión y su AFP. El identificador es el mismo de la nómina, la planilla y las provisiones: con él se cruzan.

| Lo que encuentra | Señal |
|---|---|
| Un salario por debajo del mínimo del país, en proporción a la jornada | `salary_below_minimum` |
| Un pago a quien ya se retiró, o a quien no está en el maestro | `paid_after_termination` |
| El mismo pago dos veces en el periodo | `duplicate_payment` |

## Lo que no se hace

En lo que se muestra va el identificador, nunca el nombre de la persona. Una diferencia no se llama fraude ni error: se dice cuál no coincide con su norma.
