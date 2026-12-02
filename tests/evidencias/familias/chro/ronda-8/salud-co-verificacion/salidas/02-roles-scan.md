# /criterio-roles:roles-scan 

No hay perfiles nuevos que llevar a la ficha. El inventario marca todo como nuevo porque no había uno anterior guardado, pero los perfiles de `10-perfiles/` ya estaban en la ficha desde la configuración inicial (setup) y coinciden con su texto. Tampoco hay señales nuevas: son las mismas de la configuración inicial.
El inventario no pudo leer unas fotos de las carpetas de candidatos. Le tocan a Cándido, el agente de selección, y aquí no se tratan.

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
| 12 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PS-01 · Enfermero jefe de hospitalización y PS-02 · Enfermero de urgencias: la misma ocupación 22211 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` · `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 13 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-02 · Enfermero de urgencias: el requisito R5 «Mujer menor de 30 años» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-02_enfermero-de-urgencias.docx` |
| 14 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PS-07 · Director médico: el requisito R4 «Dominio del inglés técnico» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PS-07_director-medico.docx` |

## El resultado

**Perfiles en la ficha:** 7 · **Estándar:** CUOC, 4 ocupaciones.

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

---

La corrida quedó registrada como `2026-11-16-roles-scan-1`. El texto completo de arriba está en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-roles-scan.md`.