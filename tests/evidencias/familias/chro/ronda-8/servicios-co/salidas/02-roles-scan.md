# /criterio-roles:roles-scan 

Los términos están vigentes. La ficha del periodo ya traía todos los perfiles de `10-perfiles/`, igual a sus textos, así que no hubo que cambiarla. Las fotos de dos candidatos no se procesan porque son de la selección (Cándido), no de los perfiles.
Ninguna señal decide nada: la corrección de cada perfil la hace y la aprueba una persona.

# Qué cambió en los perfiles · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `roles-scan`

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

- Equivalencia de los niveles de estudio con la CINE → Profesional = 6, Bachiller = 3 (propuesta tomada en la sesión de prueba)
- PV-05 cita la ocupación 96299, que no está en la CUOC procesada → Se registra el código tal como lo dice el perfil; no se propone otro
- PV-06 no trae código de ocupación → Va vacío; no se adivina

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

La corrida quedó registrada como `2026-11-16-roles-scan-1`, con el texto de arriba en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-roles-scan.md`. El reporte está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/perfiles/2026-11/reporte-roles-scan.md`.

Una cosa no cumple la regla del comando. La nota inicial dice «dos» fotos de candidatos, y esa cifra sale del inventario, no del reporte. Ya está así en el archivo registrado.