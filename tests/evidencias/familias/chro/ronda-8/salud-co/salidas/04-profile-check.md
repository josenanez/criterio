# /criterio-roles:profile-check 

Diez señales sobre siete perfiles: estudios que no corresponden a la ocupación, perfiles sin código en el estándar, una revisión vencida, destrezas sin recoger y requisitos sin tarea. La decisión sobre cada perfil es de una persona.

# Los perfiles contra su ocupación · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Estudios que no corresponden al nivel de competencia (`education_level_inconsistent`) | PS-03 · Auxiliar de enfermería: pide «Profesional» (CINE 6); la ocupación 32211 es de nivel 2, que suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2): pide más de lo que la ocupación exige | — | `10-perfiles/PS-03_auxiliar-de-enfermeria.docx` |
| 2 | Ídem | PS-07 · Director médico: pide «Bachiller» (CINE 3); la ocupación 13421 es de nivel 4, que suele exigir CINE 6 a 8: pide menos de lo que la ocupación exige | — | `10-perfiles/PS-07_director-medico.docx` |
| 3 | Sin código de ocupación, o código que no está en el estándar (`profile_without_occupation`) | PS-05 · Camillero: el código 32999 no está en CUOC | — | `10-perfiles/PS-05_camillero.docx` |
| 4 | Ídem | PS-06 · Coordinador de citas: no tiene código de ocupación | — | `10-perfiles/PS-06_coordinador-de-citas.docx` |
| 5 | Perfil pasó su fecha de revisión (`profile_review_overdue`) | PS-01 · Enfermero jefe de hospitalización: tocaba revisarlo el 2026-02-01 | 288 | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 6 | Destreza o conocimiento del estándar sin recoger ni justificar (`essential_skill_missing`) | PS-01: «Normativa de habilitación de servicios de salud» (ocupación 22211) | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 7 | Ídem | PS-04 · Médico general de consulta externa: «Análisis de necesidades» (ocupación 22110) | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 8 | Ídem | PS-04: «Criterio y toma de decisiones» (ocupación 22110) | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 9 | Requisito sin tarea que lo apoye (`requirement_without_task`) | PS-02 · Enfermero de urgencias: R5 «Mujer menor de 30 años» no se apoya en ninguna tarea | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 10 | Ídem | PS-07 · Director médico: R4 «Dominio del inglés técnico» no se apoya en ninguna tarea | — | `10-perfiles/PS-07_director-medico.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PS-01 · Enfermero jefe de hospitalización | 22211 · Profesionales de enfermería sintéticos | 4 | Profesional | 4 | 2 | 1 | 2026-02-01 |
| PS-02 · Enfermero de urgencias | 22211 · Profesionales de enfermería sintéticos | 4 | Profesional | 5 | 2 | 0 | 2027-03-01 |
| PS-03 · Auxiliar de enfermería | 32211 · Auxiliares de enfermería sintéticos | 2 | Profesional | 2 | 1 | 0 | 2027-02-01 |
| PS-04 · Médico general de consulta externa | 22110 · Médicos generales sintéticos | 4 | Profesional | 4 | 2 | 2 | 2027-04-01 |
| PS-05 · Camillero | 32999 | — | Bachiller | 1 | 1 | 0 | 2027-05-01 |
| PS-06 · Coordinador de citas | — | — | Profesional | 2 | 1 | 0 | 2027-05-01 |
| PS-07 · Director médico | 13421 · Directores de servicios de salud sintéticos | 4 | Bachiller | 4 | 1 | 0 | 2027-01-15 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, Colombia (sesión sin interfaz).
- ¿Periodo? → 2026-11.
- ¿Estándar y su descarga? → CUOC, `00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx`.
- ¿Equivalencia de estudios con la CINE? → Bachiller = CINE 3, Profesional = CINE 6, propuesta desde los perfiles.
- ¿Cada cuántos meses se revisa un perfil? → 12, según `00-referencia/politica-de-seleccion.pdf`.
- ¿Qué prohíbe pedir la política? → edad, sexo, estado civil, fotografía.
- ¿Dónde se guarda el estado? → `estado-talento/900888321-clinica-altos-del-valle-sintetica`.
- ¿Se deja la marca `_CRITERIO_TALENTO.txt`? → No: ningún documento la autoriza.

## Fuentes

- `10-perfiles/PS-01` a `PS-07` (los siete `.docx` citados arriba)
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

---

**Corrida registrada** como `2026-11-16-profile-check-1`, con la salida en `corridas/salida-profile-check.md`. El motor la contó con 15 hallazgos y el reporte muestra 10 señales. No sé a qué se debe la diferencia, porque el motor no la explica. Conviene revisarlo antes de citar esa cifra.

Los términos ya estaban aceptados en la versión 1.4.0 el 2026-11-16, así que no hubo que registrar nada nuevo.