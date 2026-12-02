# /criterio-roles:roles-setup talento/1792876543001-operadora-petrolera-del-oriente-sintetica

Norma quedó instalada para la Operadora Petrolera del Oriente (sintética), RUC 1792876543001. Procesé los 4 perfiles contra O*NET para el periodo 2026-11. El reporte está abajo, tal como lo escribió el motor.

- **Configuración:** `.criterio/perfiles/1792876543001/config.json`.
- **Aceptación de los términos:** la registré a nombre de José Francisco Ñáñez, con fecha 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-roles-1.4.0-2026-11-16.md` y en `.pdf`.

Este reporte solo trae las señales de ocupación, revisión y tareas. Hay requisitos que no se pueden pedir: «Buena presencia», «Profesar la religión católica» y «Hombre entre 25 y 35 años». Esos los revisa `/criterio-roles:profile-language`, y el solapamiento entre perfiles, `/criterio-roles:profile-map`.

# Los perfiles contra su ocupación · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Entidad:** Operadora Petrolera del Oriente (sintética) (1792876543001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PO-04 · Auxiliar de bodega de campo: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx` |
| 2 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PO-01 · Operador de patio de pozos: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |
| 3 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PO-01 · Operador de patio de pozos: «Mechanical» (conocimiento de la ocupación 47-5071.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |
| 4 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PO-01 · Operador de patio de pozos: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PO-01_operador-de-patio-de-pozos.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PO-01 · Operador de patio de pozos | 47-5071.00 · Roustabouts, Oil and Gas (synthetic) | — | Secundaria | 3 | 1 | 1 | 2026-01-10 |
| PO-02 · Ayudante de pozo | 47-5071.00 · Roustabouts, Oil and Gas (synthetic) | — | Secundaria | 3 | 1 | 0 | 2027-02-01 |
| PO-03 · Supervisor de campo | 47-1011.00 · First-Line Supervisors of Construction and Extraction Workers (synthetic) | — | Licenciatura | 4 | 1 | 0 | 2027-02-01 |
| PO-04 · Auxiliar de bodega de campo | — | — | Secundaria | 2 | 1 | 0 | 2027-02-01 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PO-01_operador-de-patio-de-pozos.docx`
- `10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx`
- Fuentes técnicas: F-02, F-14 (families/criterio-chro/FUENTES.es.md)

---

No dejé la marca `_CRITERIO_TALENTO.txt` ni creé la tarea diaria de las 7:00, porque nadie dio un sí explícito. Para revisar a mano lo que toca: `/criterio-roles:roles-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-16-roles-setup-1`, y lo que se mostró está en `estado-talento/1792876543001-operadora-petrolera-del-oriente-sintetica/corridas/salida-roles-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.