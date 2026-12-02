# /criterio-roles:roles-scan 

Los cuatro perfiles de `10-perfiles/` ya estaban en la ficha del periodo desde la configuración inicial y coinciden con sus documentos, así que no hubo que agregar ni corregir ninguno. Las fotografías que hay en las carpetas de candidatos no se procesan y no le corresponden a Norma.

# Qué cambió en los perfiles · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Entidad:** Operadora Petrolera del Oriente (sintética) (1792876543001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PO-01 · Operador de patio de pozos: el requisito R3 «Buena presencia» pide apariencia, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PO-03 · Supervisor de campo: el requisito R4 «Profesar la religión católica» pide la religión o las convicciones, que no se puede pedir según Ley Orgánica de Protección de Datos Personales, art. 4 (F-14) | — | — | — | `10-perfiles/PO-03_supervisor-de-campo.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PO-04 · Auxiliar de bodega de campo: el requisito R2 «Hombre entre 25 y 35 años» pide edad, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PO-04 · Auxiliar de bodega de campo: el requisito R2 «Hombre entre 25 y 35 años» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx` |
| 5 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PO-04 · Auxiliar de bodega de campo: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx` |
| 6 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PO-01 · Operador de patio de pozos: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |
| 7 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PO-01 · Operador de patio de pozos: «Mechanical» (conocimiento de la ocupación 47-5071.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |
| 8 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PO-01 · Operador de patio de pozos y PO-02 · Ayudante de pozo: la misma ocupación 47-5071.00 y 67 % de los requisitos en común | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` · `10-perfiles/PO-02_ayudante-de-pozo.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PO-01 · Operador de patio de pozos: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |

## El resultado

**Perfiles en la ficha:** 4 · **Estándar:** ONET, 2 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PO-01_operador-de-patio-de-pozos.docx`
- `10-perfiles/PO-02_ayudante-de-pozo.docx`
- `10-perfiles/PO-03_supervisor-de-campo.docx`
- `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx`
- Fuentes técnicas: F-02, F-14 (families/criterio-chro/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-16-roles-scan-1`. Lo que se mostró arriba está guardado en `estado-talento/1792876543001-operadora-petrolera-del-oriente-sintetica/corridas/salida-roles-scan.md`.