---
name: social-security-filing
description: "La planilla de la seguridad social del país —PILA en Colombia, IESS en Ecuador, PLAME en Perú— con los días y la base de cada empleado. Úsalo al cruzar la planilla con la nómina. Social security filing, PILA, IESS, PLAME."
---

# La planilla de la seguridad social

`90-aportes/`: la planilla del periodo, una fila por empleado, con los días cotizados y la base declarada (IBC en Colombia, materia gravada o remuneración asegurable en Perú). Se cruza por el identificador del empleado con el maestro y la nómina.

| Lo que encuentra | Señal |
|---|---|
| Los días de la planilla que no son los del periodo, o alguien en la planilla que no está en el maestro | `filing_mismatch` |
| Un empleado activo y con pagos que no aparece en la planilla | `employee_not_affiliated` |

## Lo que no se hace

No se presenta ni se corrige la planilla. Sin planilla no hay cruce, y se dice.
