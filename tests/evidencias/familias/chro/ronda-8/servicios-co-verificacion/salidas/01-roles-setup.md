# /criterio-roles:roles-setup talento/901777654-consultores-asociados-del-cafe-sinteticos

Soy Norma. Pongo cada perfil de cargo al lado de la ocupación de su estándar. No apruebo perfiles ni evalúo a nadie.

**La configuración.** Esta era una sesión de prueba, así que tomé la respuesta que proponían los documentos en cada pregunta:

- **Carpeta:** solo hubo una carpeta posible, `talento/901777654-consultores-asociados-del-cafe-sinteticos`, y trae 00-referencia/, 10-perfiles/, 20-vacantes/, 30-candidatos/, 40-autorizaciones/ y 50-ats/. La tomé.
- **Entidad:** Consultores Asociados del Café Sintéticos, NIT 901777654, Colombia. Periodo 2026-11.
- **Estándar:** la CUOC, desde `00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx`. Lo probé con la ocupación 24211 (Consultores de gestión sintéticos) y la trajo.
- **Estudios frente a la CINE:** Bachiller → 3 y Profesional → 6. Son los dos niveles que usan los perfiles.
- **Revisión de perfiles:** cada 12 meses, según la política de selección.
- **Lo que la política prohíbe pedir:** edad, sexo, estado civil y fotografía.
- **Dónde queda lo que encuentro:** en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos`.
- **Términos (versión 1.6):** se mostró el texto tal cual y quedan aceptados por José Francisco Ñáñez con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-roles-1.4.0-2026-11-16.md` y en el `.pdf` del mismo nombre.
- **Marca:** dejé `_CRITERIO_TALENTO.txt` en la carpeta.
- **Configuración:** quedó en `.criterio/perfiles/901777654/config.json`.

Este reporte solo cubre profile-check. Los requisitos que la ley o la política no permiten pedir salen con `/criterio-roles:profile-language`, y los perfiles que se solapan, con `/criterio-roles:profile-map`. PV-06 no trae código de ocupación y lo dejé vacío: necesita que una persona lo confirme.

# Los perfiles contra su ocupación · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-check`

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

- Equivalencia de los niveles de estudio con la CINE → Bachiller → CINE 3, Profesional → CINE 6 (propuesta desde los perfiles; sesión de prueba)
- PV-06 no trae código de ocupación → Se deja vacío; no se propuso uno porque no hubo quien lo confirmara

## Fuentes

- `10-perfiles/PV-01_consultor-de-procesos.docx`
- `10-perfiles/PV-02_consultor-de-mejora-continua.docx`
- `10-perfiles/PV-03_auxiliar-administrativo.docx`
- `10-perfiles/PV-04_contador-de-clientes.docx`
- `10-perfiles/PV-05_mensajero.docx`
- `10-perfiles/PV-06_coordinador-de-cuentas.docx`
- `10-perfiles/PV-07_director-de-servicios.docx`
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

## Cuándo vuelvo

No dejé tarea programada porque nadie dio el sí que hace falta para crearla. Para revisar los perfiles, corre `/criterio-roles:roles-wake` a mano.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---
Esta salida quedó guardada en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-roles-setup.md`, y la corrida quedó registrada como `2026-11-16-roles-setup-1`.