# /criterio-roles:profile-check 

Corrí `profile-check` sobre Ensambladora del Callao Sintética (20608765432) con fecha 2026-11-16 y quedó registrada como `2026-11-16-profile-check-1`. Los términos ya estaban vigentes (versión 1.6, aceptación instalada 1.2.0), así que no registré ninguna aceptación nueva. No hice ninguna pregunta.

El reporte lo escribió el motor y va tal cual:

# Los perfiles contra su ocupación · Ensambladora del Callao Sintética · periodo 2026-11

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.2.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PM-04 · Auxiliar de bodega de planta: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx` |
| 2 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PM-01 · Operario de ensamble: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 3 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PM-01 · Operario de ensamble: «Production and Processing» (conocimiento de la ocupación 51-2092.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 4 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PM-01 · Operario de ensamble: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PM-01 · Operario de ensamble | 51-2092.00 · Team Assemblers (synthetic) | — | Secundaria | 3 | 1 | 1 | 2026-01-10 |
| PM-02 · Operario de línea | 51-2092.00 · Team Assemblers (synthetic) | — | Secundaria | 3 | 1 | 0 | 2027-02-01 |
| PM-03 · Supervisor de producción | 51-1011.00 · First-Line Supervisors of Production and Operating Workers (synthetic) | — | Licenciatura | 4 | 1 | 0 | 2027-02-01 |
| PM-04 · Auxiliar de bodega de planta | — | — | Secundaria | 2 | 1 | 0 | 2027-02-01 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PM-01_operario-de-ensamble.docx`
- `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx`
- Fuentes técnicas: F-02, F-15 (families/criterio-chro/FUENTES.es.md)

La salida quedó guardada en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-profile-check.md`. Es una copia del reporte del motor, sin la línea en blanco final.