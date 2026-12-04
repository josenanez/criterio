---
name: reference-check
description: "Las referencias laborales: cada consulta con la autorización del candidato y lo que contradice su hoja de vida. Úsalo al revisar referencias de un proceso. Reference check, candidate consent."
---

# Las referencias laborales

`60-evaluacion/referencias.*`: una fila por referencia consultada, con candidato, referente, empresa, autorizada (sí o no), fecha y contradice (sí o no, si lo que dijo el referente no coincide con la hoja de vida).

| Lo que encuentra | Señal |
|---|---|
| Una referencia consultada sin la autorización del candidato | `reference_without_consent` |
| Una referencia que contradice la hoja de vida | `reference_contradicts_cv` |

## Lo que no se hace

No se interpreta lo que dijo el referente ni se descarta al candidato: la contradicción se muestra con su cita y la persona la aclara con el candidato.
