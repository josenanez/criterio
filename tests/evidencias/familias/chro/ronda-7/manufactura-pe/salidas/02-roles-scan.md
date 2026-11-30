# /criterio-roles:roles-scan 

Los perfiles de `10-perfiles/` no cambiaron desde el setup: la ficha ya los tenía a los cuatro, así que no hubo que agregar ninguno. No aparece ninguna señal nueva. Siguen abiertas las mismas que dejó el setup, y la decisión sobre cada una le corresponde a una persona.

# Qué cambió en los perfiles · Ensambladora del Callao Sintética · periodo 2026-11

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.2.0 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PM-01 · Operario de ensamble: el requisito R3 «Buena presencia» pide apariencia, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PM-03 · Supervisor de producción: el requisito R4 «Profesar la religión católica» pide la religión o las convicciones, que no se puede pedir según Ley 29733, art. 2, numeral 5 (F-15) | — | — | — | `10-perfiles/PM-03_supervisor-de-produccion.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PM-04 · Auxiliar de bodega de planta: el requisito R2 «Hombre entre 25 y 35 años» pide edad, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PM-04 · Auxiliar de bodega de planta: el requisito R2 «Hombre entre 25 y 35 años» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx` |
| 5 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PM-04 · Auxiliar de bodega de planta: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx` |
| 6 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PM-01 · Operario de ensamble: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 7 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PM-01 · Operario de ensamble: «Production and Processing» (conocimiento de la ocupación 51-2092.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |
| 8 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PM-01 · Operario de ensamble y PM-02 · Operario de línea: la misma ocupación 51-2092.00 y 67 % de los requisitos en común | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` · `10-perfiles/PM-02_operario-de-linea.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PM-01 · Operario de ensamble: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PM-01_operario-de-ensamble.docx` |

## El resultado

**Perfiles en la ficha:** 4 · **Estándar:** ONET, 3 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PM-01_operario-de-ensamble.docx`
- `10-perfiles/PM-02_operario-de-linea.docx`
- `10-perfiles/PM-03_supervisor-de-produccion.docx`
- `10-perfiles/PM-04_auxiliar-de-bodega-de-planta.docx`
- Fuentes técnicas: F-02, F-15 (families/criterio-chro/FUENTES.es.md)

---

- **Términos:** ya estaban aceptados y vigentes desde el setup, a nombre de José Francisco Ñáñez con fecha 2026-11-16, así que no hubo que registrarlos otra vez.
- **Inventario:** marcó los 43 archivos de la carpeta como nuevos, porque no tenía un inventario anterior con qué compararlos. Aun así, el texto de los cuatro perfiles no cambió desde el setup y el cálculo no encontró ningún perfil fuera de la ficha.
- **Corrida:** quedó registrada como `2026-11-16-roles-scan-1`. Lo que se le mostró a la persona quedó en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-roles-scan.md`.