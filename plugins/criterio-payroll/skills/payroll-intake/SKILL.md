---
name: payroll-intake
description: "La carpeta de la nómina de una entidad: el maestro de empleados, la nómina del periodo, las novedades de tiempo y las provisiones en 80-nomina, y la planilla en 90-aportes. Úsalo al instalar o revisar la nómina. Payroll folder, employee master, social security filing, provisions."
---

# La carpeta de la nómina

Mercedes procesa la carpeta de talento de la entidad, la misma de Norma y Cándido, y en ella solo lo suyo:

| Carpeta | Qué va | Cómo se reconoce |
|---|---|---|
| `80-nomina/` | El maestro de empleados, la nómina del periodo, las novedades de tiempo y las provisiones de las prestaciones | Por el nombre: `maestro`, `empleados`, `nomina`, `payroll`, `novedades`, `horas_extra`, `provisiones` |
| `90-aportes/` | La planilla del periodo: PILA, IESS o PLAME | `planilla`, `pila`, `iess`, `plame`, `aportes` |
| `00-referencia/` | La política de horas extra, si la hay | `politica`, `horas_extra` |

Cada tabla en Excel o CSV, una fila por registro. Las columnas se reconocen por sus nombres habituales; lo que no se reconoce va a `columns` de la configuración con su cabecera tal cual.

## Lo que no se hace

No se mueve, renombra ni crea nada en la carpeta de la organización. No se abre un archivo que no sea de estas carpetas para la nómina.
