# /criterio-roles:roles-wake 

Hoy solo tocaba `roles-scan`, y ya terminó. Nadie dejó peticiones y los términos siguen vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-16), así que no hubo que volver a registrarlos. En `10-perfiles/` no hay perfiles nuevos, cambiados ni borrados, por eso no se llevó nada a la ficha. Las señales que ya estaban abiertas se volvieron a calcular y siguen ahí. El motor marca como no legibles dos fotos (`foto.jpg` de CAN-702 y CAN-706, en `30-candidatos/`); el reporte de perfiles no las menciona porque son de la selección.

# Qué cambió en los perfiles · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.1.0 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PT-01 · Cajero de tienda: el requisito R3 «Buena presencia» pide apariencia, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PT-03 · Supervisor de tienda: el requisito R4 «Profesar la religión católica» pide la religión o las convicciones, que no se puede pedir según Ley 81 de 2019, art. 4, numeral 11 (F-16) | — | — | — | `10-perfiles/PT-03_supervisor-de-tienda.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PT-04 · Almacenista: el requisito R2 «Mujer entre 20 y 30 años» pide edad, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PT-04_almacenista.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PT-04 · Almacenista: el requisito R2 «Mujer entre 20 y 30 años» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PT-04_almacenista.docx` |
| 5 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PT-04 · Almacenista: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PT-04_almacenista.docx` |
| 6 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PT-01 · Cajero de tienda: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 7 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PT-01 · Cajero de tienda: «Customer and Personal Service» (conocimiento de la ocupación 41-2011.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 8 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PT-01 · Cajero de tienda y PT-02 · Cajero de autoservicio: la misma ocupación 41-2011.00 y 67 % de los requisitos en común | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` · `10-perfiles/PT-02_cajero-de-autoservicio.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PT-01 · Cajero de tienda: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |

## El resultado

**Perfiles en la ficha:** 4 · **Estándar:** ONET, 3 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Estándar de ocupaciones y umbral de importancia? → O*NET 31.0 (00-referencia/onet-31-0-sintetico), exigible desde 3,5 — tomado de la política de selección
- ¿Equivalencia de los niveles de estudio con la CINE? → Secundaria = 3, Licenciatura = 6 — propuesta desde los perfiles; con O*NET no se compara
- ¿Cada cuántos meses se revisa un perfil y qué no se pide? → 12 meses; edad, sexo, estado civil, fotografía, apariencia — tomado de la política de selección

## Fuentes

- `10-perfiles/PT-01_cajero-de-tienda.docx`
- `10-perfiles/PT-02_cajero-de-autoservicio.docx`
- `10-perfiles/PT-03_supervisor-de-tienda.docx`
- `10-perfiles/PT-04_almacenista.docx`
- Fuentes técnicas: F-02, F-16 (families/criterio-chro/FUENTES.es.md)

---

Las dos corridas quedaron registradas, cada una con su salida escrita completa:
- `roles-scan`: `2026-11-16-roles-scan-2`
- `roles-wake`: `2026-11-16-roles-wake-1`