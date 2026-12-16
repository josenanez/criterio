---
name: payroll-concepts
description: "Qué es cada concepto de la nómina —básico, aporte, hora extra, prestación— para que el motor sepa con qué norma compararlo. Úsalo al confirmar la equivalencia de los conceptos en el setup o cuando aparece uno nuevo. Payroll items, earning codes, mapping."
---

# Qué es cada concepto de la nómina

Cada nómina nombra sus conceptos a su manera. El motor los propone con `conceptos` y la persona confirma; lo confirmado queda en `payroll.concepts` como `{"concepto tal cual": "equivalencia"}`.

| Equivalencia | Qué es | Con qué se compara |
|---|---|---|
| `basico`, `salarial` | Lo que es salario | Entra a la base de los aportes |
| `no_salarial`, `auxilio_transporte` | Lo que no es salario | No entra a la base |
| `extra_diurna`, `extra_nocturna`, `dominical`, `recargo_nocturno`, `suplementaria`, `extraordinaria`, `extra_primeras_dos`, `extra_siguientes` | Horas con recargo | Su recargo sobre la hora ordinaria |
| `caja_empleador`, `sena_empleador`, `icbf_empleador` | Parafiscales de Colombia | Su tasa sobre la nómina mensual de salarios; SENA e ICBF no se exigen si la entidad está exonerada y la persona devenga menos de 10 SMMLV |
| `salud_empleado`, `pension_empleado`, `salud_empleador`, `pension_empleador`, `iess_personal`, `iess_patronal`, `onp`, `afp_aporte`, `afp_prima`, `afp_comision`, `essalud` | Aportes | Su tasa sobre su base |
| `prima`, `cesantias`, `intereses_cesantias`, `vacaciones`, `decimo_tercero`, `decimo_cuarto`, `fondos_reserva`, `cts`, `gratificacion`, `bonificacion_extraordinaria`, `liquidacion` | Prestaciones y liquidación | Lo causado y su fecha |

| Lo que encuentra | Señal |
|---|---|
| Un aporte que no es su tasa sobre su base | `contribution_miscalculated` |
| La base de la planilla que no es la de los conceptos salariales | `contribution_base_wrong` |
| Una hora pagada por debajo de su recargo | `overtime_rate_wrong` |

## Lo que no se hace

**Nunca se adivina una equivalencia.** Un concepto sin confirmar queda fuera del cálculo y el reporte lo dice. Si la organización trata un concepto distinto de lo que la norma dice, se registra lo que la persona confirma y la diferencia la decide ella.
