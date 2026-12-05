---
name: salary-bands
description: "Las bandas salariales de cada perfil y los salarios contra su banda y entre pares del mismo perfil, cada persona por su código. Úsalo al revisar la compensación contra la política. Salary bands, pay equity, same-role pay gap."
---

# Las bandas salariales

`70-compensacion/bandas.*`: una fila por perfil, con su mínimo y su máximo. `70-compensacion/salarios.*`: una fila por persona, con su código (nunca su nombre), su perfil, su salario y, si la hay, la justificación registrada de su posición en la banda.

La diferencia que la organización tolera entre dos personas del mismo perfil la fija su política de compensación en `compensation.gap_pct`. Sin ese número no se comparan pares.

| Lo que encuentra | Señal |
|---|---|
| Un salario por debajo del mínimo o por encima del máximo de su banda | `salary_outside_band` |
| Un perfil con personas y sin banda salarial | `profile_without_band` |
| Dos personas del mismo perfil con una diferencia mayor que `compensation.gap_pct` y ninguna justificación registrada | `pay_gap_unexplained` |

## Lo que no se hace

No se usa ningún dato personal —sexo, edad, origen— para comparar: la equidad se mide entre quienes tienen el mismo perfil. No se propone un salario ni se juzga una justificación: la decisión es de la persona.
