# /criterio-roles:profile-check 

Los términos (v1.6) ya estaban vigentes con la aceptación registrada, así que no hubo que registrar nada nuevo. No se hizo ninguna pregunta que requiriera respuesta.

# Los perfiles contra su ocupación · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.1.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `profile_without_occupation` | PT-04 · Almacenista: no tiene un código de ocupación que lo ate a un estándar | — | `10-perfiles/PT-04_almacenista.docx` |
| 2 | `profile_review_overdue` | PT-01 · Cajero de tienda: tocaba revisarlo el 2026-01-10 | 310 | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 3 | `essential_skill_missing` | PT-01 · Cajero de tienda: «Customer and Personal Service» (conocimiento de la ocupación 41-2011.00 en O*NET) no está en el perfil, ni el perfil dice por qué no aplica | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 4 | `requirement_without_task` | PT-01 · Cajero de tienda: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PT-01 · Cajero de tienda | 41-2011.00 · Cashiers (synthetic) | — | Secundaria | 3 | 1 | 1 | 2026-01-10 |
| PT-02 · Cajero de autoservicio | 41-2011.00 · Cashiers (synthetic) | — | Secundaria | 3 | 1 | 0 | 2027-02-01 |
| PT-03 · Supervisor de tienda | 41-1011.00 · First-Line Supervisors of Retail Sales Workers (synthetic) | — | Licenciatura | 4 | 1 | 0 | 2027-02-01 |
| PT-04 · Almacenista | — | — | Secundaria | 2 | 1 | 0 | 2027-02-01 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Estándar de ocupaciones y umbral de importancia? → O*NET 31.0 (00-referencia/onet-31-0-sintetico), exigible desde 3,5, tomado de la política de selección.
- ¿Equivalencia de los niveles de estudio con la CINE? → Secundaria = 3, Licenciatura = 6, propuesta desde los perfiles. Con O*NET no se compara.
- ¿Cada cuántos meses se revisa un perfil y qué no se pide? → 12 meses. No se piden edad, sexo, estado civil, fotografía ni apariencia, tomado de la política de selección.

## Fuentes

- `10-perfiles/PT-01_cajero-de-tienda.docx`
- `10-perfiles/PT-04_almacenista.docx`
- Fuentes técnicas: F-02, F-16 (families/criterio-chro/FUENTES.es.md)

La corrida quedó registrada como `2026-11-16-profile-check-1`. La salida completa está en `estado-talento/15565432122012-almacenes-del-istmo-sinteticos/corridas/salida-profile-check.md`.