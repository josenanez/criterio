# /criterio-roles:roles-setup talento/900888321-clinica-altos-del-valle-sintetica

Soy Norma. Pongo cada perfil de cargo al lado de la ocupación de su estándar; no apruebo perfiles ni evalúo a nadie.

Norma quedó lista para la Clínica Altos del Valle Sintética (NIT 900888321). La CUOC se procesa, José Francisco Ñáñez aceptó los términos 1.6 y la carpeta tiene la marca `_CRITERIO_TALENTO.txt`. El comprobante de la aceptación está en `.criterio/terminos/aceptacion-criterio-roles-1.4.0-2026-11-16.md` y en `.pdf`.
Este reporte compara cada perfil con su ocupación. Hay dos revisiones aparte: los requisitos que la ley o la política no permiten pedir se ven con `/criterio-roles:profile-language`, y los perfiles que se solapan con `/criterio-roles:profile-map`.

# Los perfiles contra su ocupación · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PS-03 · Auxiliar de enfermería: pide «Profesional» (CINE 6); la ocupación 32211 es de nivel de competencia 2, que suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2): pide más de lo que la ocupación exige | — | — | — | `10-perfiles/PS-03_auxiliar-de-enfermeria.docx` |
| 2 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PS-07 · Director médico: pide «Bachiller» (CINE 3); la ocupación 13421 es de nivel de competencia 4, que suele exigir CINE 6 a 8 (CUOC 2026, numeral 3.2): pide menos de lo que la ocupación exige | — | — | — | `10-perfiles/PS-07_director-medico.docx` |
| 3 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PS-05 · Camillero: el código 32999 no está en CUOC | — | — | — | `10-perfiles/PS-05_camillero.docx` |
| 4 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PS-06 · Coordinador de citas: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PS-06_coordinador-de-citas.docx` |
| 5 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PS-01 · Enfermero jefe de hospitalización: tocaba revisarlo el 2026-02-01 | — | — | 288 | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 6 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PS-01 · Enfermero jefe de hospitalización: «Normativa de habilitación de servicios de salud» (conocimiento de la ocupación 22211 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 7 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PS-04 · Médico general de consulta externa: «Análisis de necesidades» (destreza de la ocupación 22110 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 8 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-02 · Enfermero de urgencias: el requisito R5 «Mujer menor de 30 años» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-07 · Director médico: el requisito R4 «Dominio del inglés técnico» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-07_director-medico.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PS-01 · Enfermero jefe de hospitalización | 22211 · Profesionales de enfermería sintéticos | 4 | Profesional | 4 | 2 | 1 | 2026-02-01 |
| PS-02 · Enfermero de urgencias | 22211 · Profesionales de enfermería sintéticos | 4 | Profesional | 5 | 2 | 0 | 2027-03-01 |
| PS-03 · Auxiliar de enfermería | 32211 · Auxiliares de enfermería sintéticos | 2 | Profesional | 2 | 1 | 0 | 2027-02-01 |
| PS-04 · Médico general de consulta externa | 22110 · Médicos generales sintéticos | 4 | Profesional | 4 | 2 | 1 | 2027-04-01 |
| PS-05 · Camillero | 32999 | — | Bachiller | 1 | 1 | 0 | 2027-05-01 |
| PS-06 · Coordinador de citas | — | — | Profesional | 2 | 1 | 0 | 2027-05-01 |
| PS-07 · Director médico | 13421 · Directores de servicios de salud sintéticos | 4 | Bachiller | 4 | 1 | 0 | 2027-01-15 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de talento de la entidad? → Sí: talento/900888321-clinica-altos-del-valle-sintetica (única candidata).
- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, CO (nombre de la carpeta y política de selección).
- ¿Periodo? → 2026-11.
- ¿Estándar de ocupaciones y su descarga? → CUOC, 00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx.
- ¿Equivalencia de los niveles de estudio con la CINE? → Bachiller = 3, Profesional = 6 (los dos niveles que traen los perfiles).
- ¿Cada cuántos meses se revisa un perfil? → 12, según la política de selección.
- ¿Qué prohíbe pedir la política? → Edad, sexo, estado civil, fotografía, según la política de selección.
- ¿Dónde se guarda el estado? → estado-talento/900888321-clinica-altos-del-valle-sintetica.
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-11-16.
- ¿Se deja la marca _CRITERIO_TALENTO.txt? → Sí.

## Fuentes

- `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx`
- `10-perfiles/PS-02_enfermero-de-urgencias.docx`
- `10-perfiles/PS-03_auxiliar-de-enfermeria.docx`
- `10-perfiles/PS-04_medico-general-de-consulta-externa.docx`
- `10-perfiles/PS-05_camillero.docx`
- `10-perfiles/PS-06_coordinador-de-citas.docx`
- `10-perfiles/PS-07_director-medico.docx`
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. Nadie aceptó la tarea programada, así que la revisión se corre a mano con `/criterio-roles:roles-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.