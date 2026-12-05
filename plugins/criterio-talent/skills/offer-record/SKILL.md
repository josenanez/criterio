---
name: offer-record
description: "Cada oferta contra la banda salarial del perfil de su vacante, y la aprobación de la excepción cuando queda fuera. Úsalo al revisar las ofertas de un proceso de selección. Job offer, salary band, exception approval."
---

# Las ofertas

`60-evaluacion/ofertas.*`: una fila por oferta, con la vacante, el candidato, el salario ofrecido, la fecha y, si la oferta queda fuera de la banda, la aprobación de la excepción (el acta o el documento que la aprueba). La banda es la del perfil de la vacante, en `70-compensacion/bandas`.

| Lo que encuentra | Señal |
|---|---|
| Una oferta fuera de la banda del perfil, sin la aprobación de la excepción | `offer_outside_band` |
| Una oferta cuya vacante no tiene un perfil con banda | `offer_without_band` |

## Lo que no se hace

No se propone el salario ni se juzga la excepción: la decisión es de la persona.
