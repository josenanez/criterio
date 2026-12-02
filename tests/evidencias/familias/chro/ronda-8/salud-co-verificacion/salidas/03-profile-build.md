# /criterio-roles:profile-build 

I didn't build a draft profile because no occupation was given: your argument has no occupation code and no job title, and I won't make one up.

The terms are still in force (criterio-roles 1.4.0, terms 1.6, accepted by José Francisco Ñáñez on 2026-11-16), so nothing needed registering.

I looked in the documents for an occupation to suggest, and there isn't one:

- **Occupations in the standard with no profile:** none. The downloaded file (`00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx`) has 4 occupations, and each already has a profile:
  - 22211: PS-01 and PS-02
  - 32211: PS-03
  - 22110: PS-04
  - 13421: PS-07
- **Profiles that need an occupation:** PS-05 · Camillero (stretcher bearer), whose code 32999 isn't in CUOC (Colombia's official occupation classification), and PS-06 · Coordinador de citas (appointments coordinator), which has no code. Neither job title is in the file's list of job titles, so I can't suggest an occupation for them.

To get the draft, run `/criterio-roles:profile-build` again with either a CUOC occupation code (for example `32211`) or a job title that's in that list. For stretcher bearer or appointments coordinator, someone first has to put the full official CUOC 2026 download in `00-referencia/estandar/`. The current file is a synthetic test version with only those 4 occupations.

Nothing was written to `perfiles/borradores/` or `10-perfiles/`. I saved what I showed you to `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-profile-build.md` and logged the run as `2026-11-16-profile-build-1`, with `sin-ocupacion` (no occupation) as the case.