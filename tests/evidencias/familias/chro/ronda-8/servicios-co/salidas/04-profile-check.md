# /criterio-roles:profile-check 

Términos vigentes. Revisé los 7 perfiles del periodo 2026-11 contra su ocupación en el estándar. Este es el reporte tal cual lo escribió el motor.

# Los perfiles contra su ocupación · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Estudios que no corresponden al nivel de la ocupación | PV-03 · Auxiliar administrativo: pide «Profesional» (CINE 6); la ocupación 41101 es de nivel 2 y suele exigir CINE 2 a 4 (CUOC 2026, numeral 3.2). Pide más de lo que la ocupación exige. | — | `10-perfiles/PV-03_auxiliar-administrativo.docx` |
| 2 | Estudios que no corresponden al nivel de la ocupación | PV-07 · Director de servicios: pide «Bachiller» (CINE 3); la ocupación 12190 es de nivel 4 y suele exigir CINE 6 a 8. Pide menos de lo que la ocupación exige. | — | `10-perfiles/PV-07_director-de-servicios.docx` |
| 3 | Sin código de ocupación, o código que no está en el estándar | PV-05 · Mensajero: el código 96299 no está en CUOC. | — | `10-perfiles/PV-05_mensajero.docx` |
| 4 | Sin código de ocupación, o código que no está en el estándar | PV-06 · Coordinador de cuentas: no tiene código de ocupación. | — | `10-perfiles/PV-06_coordinador-de-cuentas.docx` |
| 5 | Perfil con la revisión vencida | PV-01 · Consultor de procesos: tocaba revisarlo el 2026-01-20. | 300 | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 6 | Destreza o conocimiento del estándar sin recoger | PV-01: «Gestión de proyectos» (ocupación 24211) no está en el perfil ni se dice por qué no aplica. | — | `10-perfiles/PV-01_consultor-de-procesos.docx` |
| 7 | Destreza o conocimiento del estándar sin recoger | PV-04 · Contador de clientes: «Análisis de procesos» (ocupación 24111) no está en el perfil ni se dice por qué no aplica. | — | `10-perfiles/PV-04_contador-de-clientes.docx` |
| 8 | Requisito sin tarea que lo apoye | PV-02 · Consultor de mejora continua: R5 «Hombre menor de 40 años» no se apoya en ninguna tarea. | — | `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |
| 9 | Requisito sin tarea que lo apoye | PV-07 · Director de servicios: R4 «Dominio del inglés de negocios» no se apoya en ninguna tarea. | — | `10-perfiles/PV-07_director-de-servicios.docx` |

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

- Equivalencia de los niveles de estudio con la CINE → Profesional = 6, Bachiller = 3 (propuesta tomada en la sesión de prueba).
- PV-05 cita la ocupación 96299, que no está en la CUOC procesada → se registra el código tal como lo dice el perfil; no se propone otro.
- PV-06 no trae código de ocupación → va vacío; no se adivina.

## Fuentes

- `10-perfiles/PV-01` a `PV-07` (siete perfiles, en `.docx`)
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

---

**Corrida registrada:** `2026-11-16-profile-check-1`. La salida completa está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-profile-check.md`.

**Aviso:** el comando decía registrar la aceptación de términos a nombre de José Francisco Ñáñez. No hizo falta, porque los términos ya estaban vigentes (aceptados en la versión 1.4.0), y no registré una aceptación nueva.