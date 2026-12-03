# /criterio-roles:roles-wake 

Hoy tocaba la revisión semanal de los perfiles. No hay peticiones abiertas y los términos 1.6 ya estaban aceptados. El inventario no trae perfiles nuevos ni cambiados, así que la ficha del periodo se volvió a calcular con lo que ya había. Dos fotos de `30-candidatos/` no se pueden leer porque el formato .jpg no está soportado, pero no forman parte de los perfiles.

# Qué cambió en los perfiles · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.1 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PV-02 · Consultor de mejora continua: el requisito R5 «Hombre menor de 40 años» pide edad, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PV-02 · Consultor de mejora continua: el requisito R5 «Hombre menor de 40 años» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PV-04 · Contador de clientes: el requisito R4 «Gozar de buen estado de salud» pide la salud, que no se puede pedir según Ley 1581 de 2012, art. 5 (F-10) | — | — | — | `10-perfiles/PV-04_contador-de-clientes.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PV-06 · Coordinador de cuentas: el requisito R2 «Estado civil casado» pide estado civil, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PV-06_coordinador-de-cuentas.docx` |
| 5 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PV-03 · Auxiliar administrativo: pide «Profesional» (CINE 6); la ocupación 41101 es de nivel de competencia 2, que suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2): pide más de lo que la ocupación exige | — | — | — | `10-perfiles/PV-03_auxiliar-administrativo.docx` |
| 6 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PV-07 · Director de servicios: pide «Bachiller» (CINE 3); la ocupación 12190 es de nivel de competencia 4, que suele exigir CINE 6 a 8 (CUOC 2026, numeral 3.2): pide menos de lo que la ocupación exige | — | — | — | `10-perfiles/PV-07_director-de-servicios.docx` |
| 7 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PV-05 · Mensajero: el código 96299 no está en CUOC | — | — | — | `10-perfiles/PV-05_mensajero.docx` |
| 8 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PV-06 · Coordinador de cuentas: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PV-06_coordinador-de-cuentas.docx` |
| 9 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PV-01 · Consultor de procesos: tocaba revisarlo el 2026-01-20 | — | — | 300 | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 10 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PV-01 · Consultor de procesos: «Gestión de proyectos» (conocimiento de la ocupación 24211 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 11 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PV-04 · Contador de clientes: «Análisis de procesos» (destreza de la ocupación 24111 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PV-04_contador-de-clientes.docx` |
| 12 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PV-01 · Consultor de procesos y PV-02 · Consultor de mejora continua: la misma ocupación 24211 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PV-01_consultor-de-procesos.docx` · `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 13 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PV-02 · Consultor de mejora continua: el requisito R5 «Hombre menor de 40 años» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 14 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PV-07 · Director de servicios: el requisito R4 «Dominio del inglés de negocios» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PV-07_director-de-servicios.docx` |

## El resultado

**Perfiles en la ficha:** 7 · **Estándar:** CUOC, 4 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- Carpeta de la entidad → talento/901777654-consultores-asociados-del-cafe-sinteticos (única candidata)
- Entidad, identificación fiscal y país → Consultores Asociados del Café Sintéticos, 901777654, CO
- Periodo → 2026-11
- Estándar de ocupaciones y su descarga → CUOC, 00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx
- Equivalencia de los niveles de estudio con la CINE → Bachiller = 3, Profesional = 6
- Cada cuántos meses se revisa un perfil → 12, según la política de selección
- Lo que la política prohíbe pedir → edad, sexo, estado civil, fotografía, según la política de selección
- Dónde se guarda el estado → estado-talento/901777654-consultores-asociados-del-cafe-sinteticos
- Marcar la carpeta con _CRITERIO_TALENTO.txt → sí
- Términos 1.6 → aceptados por José Francisco Ñáñez, 2026-11-16

## Fuentes

- `10-perfiles/PV-01_consultor-de-procesos.docx`
- `10-perfiles/PV-02_consultor-de-mejora-continua.docx`
- `10-perfiles/PV-03_auxiliar-administrativo.docx`
- `10-perfiles/PV-04_contador-de-clientes.docx`
- `10-perfiles/PV-05_mensajero.docx`
- `10-perfiles/PV-06_coordinador-de-cuentas.docx`
- `10-perfiles/PV-07_director-de-servicios.docx`
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

---

Dejé registradas las dos corridas, `2026-11-16-roles-scan-2` y `2026-11-16-roles-wake-1`. Lo que se mostró quedó guardado en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/`. Hoy no tocaba profile-check, profile-language ni profile-map, así que no se generaron sus reportes.