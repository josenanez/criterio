# /criterio-roles:roles-wake 

Hoy tocaba la revisión semanal de los perfiles (`roles-scan`). El inventario no trae documentos nuevos, cambiados ni borrados, y la ficha ya recoge todos los perfiles. Las señales del periodo siguen abiertas. Cada una la decide quien firma los perfiles.

# Qué cambió en los perfiles · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PS-02 · Enfermero de urgencias: el requisito R5 «Mujer menor de 30 años» pide edad, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PS-02 · Enfermero de urgencias: el requisito R5 «Mujer menor de 30 años» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PS-04 · Médico general de consulta externa: el requisito R4 «Gozar de buen estado de salud» pide la salud, que no se puede pedir según Ley 1581 de 2012, art. 5 (F-10) | — | — | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PS-06 · Coordinador de citas: el requisito R2 «Estado civil soltero» pide estado civil, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PS-06_coordinador-de-citas.docx` |
| 5 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PS-03 · Auxiliar de enfermería: pide «Profesional» (CINE 6); la ocupación 32211 es de nivel de competencia 2, que suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2): pide más de lo que la ocupación exige | — | — | — | `10-perfiles/PS-03_auxiliar-de-enfermeria.docx` |
| 6 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PS-07 · Director médico: pide «Bachiller» (CINE 3); la ocupación 13421 es de nivel de competencia 4, que suele exigir CINE 6 a 8 (CUOC 2026, numeral 3.2): pide menos de lo que la ocupación exige | — | — | — | `10-perfiles/PS-07_director-medico.docx` |
| 7 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PS-05 · Camillero: el código 32999 no está en CUOC | — | — | — | `10-perfiles/PS-05_camillero.docx` |
| 8 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PS-06 · Coordinador de citas: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PS-06_coordinador-de-citas.docx` |
| 9 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PS-01 · Enfermero jefe de hospitalización: tocaba revisarlo el 2026-02-01 | — | — | 288 | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 10 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PS-01 · Enfermero jefe de hospitalización: «Normativa de habilitación de servicios de salud» (conocimiento de la ocupación 22211 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` |
| 11 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PS-04 · Médico general de consulta externa: «Análisis de necesidades» (destreza de la ocupación 22110 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 12 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PS-04 · Médico general de consulta externa: «Criterio y toma de decisiones» (destreza de la ocupación 22110 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PS-04_medico-general-de-consulta-externa.docx` |
| 13 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PS-01 · Enfermero jefe de hospitalización y PS-02 · Enfermero de urgencias: la misma ocupación 22211 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` · `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 14 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-02 · Enfermero de urgencias: el requisito R5 «Mujer menor de 30 años» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 15 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-07 · Director médico: el requisito R4 «Dominio del inglés técnico» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-07_director-medico.docx` |

## El resultado

**Perfiles en la ficha:** 7 · **Estándar:** CUOC, 4 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, Colombia — tomada del nombre de la carpeta y la política de selección (sesión sin interfaz).
- ¿Periodo? → 2026-11 (sesión sin interfaz).
- ¿Estándar de ocupaciones y su descarga? → CUOC, 00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx (sesión sin interfaz).
- ¿Equivalencia de los niveles de estudio con la CINE? → Bachiller = CINE 3, Profesional = CINE 6 — propuesta desde los perfiles (sesión sin interfaz).
- ¿Cada cuántos meses se revisa un perfil? → 12, según 00-referencia/politica-de-seleccion.pdf (sesión sin interfaz).
- ¿Qué prohíbe pedir la política? → edad, sexo, estado civil, fotografía, según 00-referencia/politica-de-seleccion.pdf (sesión sin interfaz).
- ¿Dónde se guarda el estado? → estado-talento/900888321-clinica-altos-del-valle-sintetica (sesión sin interfaz).
- ¿Se deja la marca _CRITERIO_TALENTO.txt? → No: ningún documento la autoriza (sesión sin interfaz).

## Fuentes

- `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx`
- `10-perfiles/PS-02_enfermero-de-urgencias.docx`
- `10-perfiles/PS-03_auxiliar-de-enfermeria.docx`
- `10-perfiles/PS-04_medico-general-de-consulta-externa.docx`
- `10-perfiles/PS-05_camillero.docx`
- `10-perfiles/PS-06_coordinador-de-citas.docx`
- `10-perfiles/PS-07_director-medico.docx`
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

---

Las dos corridas quedaron registradas con el caso 2026-11:
- `roles-scan`: `2026-11-16-roles-scan-2`
- `roles-wake`: `2026-11-16-roles-wake-1`

Los términos ya estaban vigentes y no hubo que registrar otra aceptación. No había peticiones abiertas. Hoy no tocaba profile-check, profile-language ni profile-map.