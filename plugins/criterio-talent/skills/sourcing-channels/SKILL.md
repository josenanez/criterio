---
name: sourcing-channels
description: "Los canales donde se publica cada vacante contra el mínimo que pide la política de selección. Úsalo al revisar dónde se publicó una vacante o al configurar el mínimo de canales. Sourcing channels, job postings."
---

# Los canales de cada vacante

`60-evaluacion/publicaciones.*`: una fila por publicación, con vacante, canal y fecha: la bolsa pública de empleo del país, la exportación del ATS, LinkedIn Recruiter u otro canal que la organización use. El agente no entra a esos sitios ni raspa perfiles: procesa lo que la organización exporta.

| Lo que encuentra | Señal |
|---|---|
| Una vacante publicada en menos canales que `selection.vacancy.min_channels` | `vacancy_single_channel` |

Publicar en un solo canal no es una falta por sí mismo: la política decide cuántos pide, y sin ese mínimo no se compara.
