# /criterio-roles:roles-setup talento/15565432122012-almacenes-del-istmo-sinteticos

Norma quedó configurada para Almacenes del Istmo Sintéticos (15565432122012), con los términos aceptados y la primera revisión de los perfiles ya corrida. No hubo nadie para contestar, así que tomé cada respuesta de la política de selección y de los propios perfiles.

**Lo que se configuró**
- **Carpeta:** `talento/15565432122012-almacenes-del-istmo-sinteticos`, la única que encontré. Quedó marcada con `_CRITERIO_TALENTO.txt`.
- **Entidad:** Panamá (PA), moneda USD, periodo 2026-11.
- **Estándar:** O*NET 31.0, desde `00-referencia/onet-31-0-sintetico`. Una destreza o un conocimiento es exigible desde una importancia de 3,5. Comprobé que la descarga se procesa: 41-2011.00 es «Cashiers (synthetic)» y 41-1011.00 es «First-Line Supervisors of Retail Sales Workers (synthetic)».
- **Estudios frente a la CINE:** Secundaria es 3 y Licenciatura es 6. Con O*NET esta comparación no se calcula.
- **Revisión de cada perfil:** cada 12 meses.
- **Lo que un perfil no puede pedir:** edad, sexo, estado civil, fotografía y apariencia.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-roles-1.1.0-2026-11-16.md` y `.pdf`.
- **Archivos:** la configuración está en `.criterio/perfiles/15565432122012/config.json` y lo que encuentro se guarda en `estado-talento/15565432122012-almacenes-del-istmo-sinteticos`.

Los cuatro perfiles de `10-perfiles/` quedaron en la ficha de 2026-11. El motor también levantó dos tipos de señal que este reporte no muestra: requisitos que la ley o la política no permiten pedir, y perfiles que se solapan. Para verlos, corre `/criterio-roles:profile-language` y `/criterio-roles:profile-map`.

# Los perfiles contra su ocupación · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.1.0 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PT-04 · Almacenista: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PT-04_almacenista.docx` |
| 2 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PT-01 · Cajero de tienda: tocaba revisarlo el 2026-01-10 | — | — | 310 | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 3 | Una destreza o un conocimiento de la ocupación en el estándar no está en el perfil, ni el perfil dice por qué no aplica (`essential_skill_missing`) | PT-01 · Cajero de tienda: «Customer and Personal Service» (conocimiento de la ocupación 41-2011.00 en ONET) no está en el perfil, ni el perfil dice por qué no aplica | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |
| 4 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PT-01 · Cajero de tienda: el requisito R3 «Buena presencia» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` |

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

- ¿Estándar de ocupaciones y umbral de importancia? → O*NET 31.0 (00-referencia/onet-31-0-sintetico), exigible desde 3,5 — tomado de la política de selección
- ¿Equivalencia de los niveles de estudio con la CINE? → Secundaria = 3, Licenciatura = 6 — propuesta desde los perfiles; con O*NET no se compara
- ¿Cada cuántos meses se revisa un perfil y qué no se pide? → 12 meses; edad, sexo, estado civil, fotografía, apariencia — tomado de la política de selección

## Fuentes

- `10-perfiles/PT-01_cajero-de-tienda.docx`
- `10-perfiles/PT-04_almacenista.docx`
- Fuentes técnicas: F-02, F-16 (families/criterio-chro/FUENTES.es.md)

---

**Cuándo vuelvo:** no dejé una revisión diaria programada, porque necesita un sí explícito y en esta sesión no había nadie para darlo. Para correrla a mano: `/criterio-roles:roles-wake`.

La corrida quedó registrada como `2026-11-16-roles-setup-1`, y lo que se mostró está en `estado-talento/15565432122012-almacenes-del-istmo-sinteticos/corridas/salida-roles-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.