# /criterio-roles:roles-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Norma ya quedó instalada para **Consultores Asociados del Café Sintéticos (NIT 901777654, Colombia)**, periodo 2026-11, y procesó los 7 perfiles de `10-perfiles/` contra la CUOC.

**Cómo quedó:**
- **Configuración:** en `.criterio/perfiles/901777654/config.json`.
- **Términos 1.6:** quedan aceptados a nombre de José Francisco Ñáñez el 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-roles-1.5.1-2026-11-16.md` (y `.pdf`).
- **Marca:** dejé `_CRITERIO_TALENTO.txt` en la carpeta de la entidad.
- **Respuestas:** nadie contestó las preguntas, así que tomé la sugerida en cada una:
  - **De la política de selección:** la revisión cada 12 meses y lo que no se pide (edad, sexo, estado civil, fotografía).
  - **De los perfiles:** la equivalencia de estudios, que propuse yo: Bachiller = CINE 3 y Profesional = CINE 6. Conviene que una persona la confirme.
- **Lo que este reporte no trae:** los requisitos que la ley o la política no permiten pedir y los perfiles que se solapan los muestran `/criterio-roles:profile-language` y `/criterio-roles:profile-map`.

---

# Los perfiles contra su ocupación · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.1 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PV-03 · Auxiliar administrativo: pide «Profesional» (CINE 6); la ocupación 41101 es de nivel de competencia 2, que suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2): pide más de lo que la ocupación exige | — | — | — | `10-perfiles/PV-03_auxiliar-administrativo.docx` |
| 2 | El nivel de estudios que pide el perfil no corresponde al nivel de competencia de su ocupación (`education_level_inconsistent`) | PV-07 · Director de servicios: pide «Bachiller» (CINE 3); la ocupación 12190 es de nivel de competencia 4, que suele exigir CINE 6 a 8 (CUOC 2026, numeral 3.2): pide menos de lo que la ocupación exige | — | — | — | `10-perfiles/PV-07_director-de-servicios.docx` |
| 3 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PV-05 · Mensajero: el código 96299 no está en CUOC | — | — | — | `10-perfiles/PV-05_mensajero.docx` |
| 4 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PV-06 · Coordinador de cuentas: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PV-06_coordinador-de-cuentas.docx` |
| 5 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PV-01 · Consultor de procesos: tocaba revisarlo el 2026-01-20 | — | — | 300 | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 6 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PV-01 · Consultor de procesos: «Gestión de proyectos» (conocimiento de la ocupación 24211 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 7 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PV-04 · Contador de clientes: «Análisis de procesos» (destreza de la ocupación 24111 en CUOC) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PV-04_contador-de-clientes.docx` |
| 8 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PV-02 · Consultor de mejora continua: el requisito R5 «Hombre menor de 40 años» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PV-07 · Director de servicios: el requisito R4 «Dominio del inglés de negocios» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PV-07_director-de-servicios.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PV-01 · Consultor de procesos | 24211 · Consultores de gestión sintéticos | 4 | Profesional | 4 | 2 | 1 | 2026-01-20 |
| PV-02 · Consultor de mejora continua | 24211 · Consultores de gestión sintéticos | 4 | Profesional | 5 | 2 | 0 | 2027-03-01 |
| PV-03 · Auxiliar administrativo | 41101 · Auxiliares administrativos sintéticos | 2 | Profesional | 2 | 1 | 0 | 2027-02-01 |
| PV-04 · Contador de clientes | 24111 · Contadores sintéticos | 4 | Profesional | 4 | 2 | 1 | 2027-04-01 |
| PV-05 · Mensajero | 96299 | — | Bachiller | 1 | 1 | 0 | 2027-05-01 |
| PV-06 · Coordinador de cuentas | — | — | Profesional | 2 | 1 | 0 | 2027-05-01 |
| PV-07 · Director de servicios | 12190 · Directores de servicios a empresas sintéticos | 4 | Bachiller | 4 | 1 | 0 | 2027-01-15 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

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

**Cuándo vuelvo:** sin reloj. La tarea programada solo se crea con un sí explícito, y en esta prueba no lo hubo. Para correrla a mano: `/criterio-roles:roles-wake`.

El reporte quedó en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/perfiles/2026-11/reporte-profile-check.md`. Lo que se mostró quedó en `corridas/salida-roles-setup.md` y la corrida quedó registrada como `2026-11-16-roles-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.