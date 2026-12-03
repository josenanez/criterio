# /criterio-roles:roles-setup talento/23456789000155-banco-bandeirante-sintetico

Norma quedó instalada sobre el Banco Bandeirante Sintético, se procesaron los 6 perfiles y el primer reporte está abajo.

- **Configuración:** `.criterio/perfiles/23456789000155/config.json`.
- **Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-roles-1.5.2-2026-11-16.md` y `.pdf`, a nombre de José Francisco Ñáñez.
- **Marca:** `_CRITERIO_TALENTO.txt` quedó en la carpeta de la entidad.

La exportación de la CBO es sintética y trae solo 4 ocupaciones: «no está en la CBO» quiere decir que no está en esa exportación. Este reporte no muestra los requisitos que la política prohíbe pedir; salen en `/criterio-roles:profile-language`.

# Los perfiles contra su ocupación · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.2 · **Comando:** `profile-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PC-05 · Caixa: el código 4211-99 no está en CBO | — | — | — | `10-perfiles/PC-05_caixa.docx` |
| 2 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PC-06 · Coordenador de cobrança: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PC-06_coordenador-de-cobranca.docx` |
| 3 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PC-01 · Contador: tocaba revisarlo el 2026-03-01 | — | — | 260 | `10-perfiles/PC-01_contador.docx` |
| 4 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PC-02 · Contador tributário: el requisito R5 «Homem com menos de 35 anos» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PC-02_contador-tributario.docx` |

## El resultado

| Perfil | Ocupación | Nivel | Estudios | Requisitos | Tareas | Del estándar sin recoger | Revisión |
|---|---|---|---|---|---|---|---|
| PC-01 · Contador | 2522-10 · Contador | — | Superior completo | 4 | 2 | 0 | 2026-03-01 |
| PC-02 · Contador tributário | 2522-10 · Contador | — | Superior completo | 5 | 2 | 0 | 2027-03-01 |
| PC-03 · Auxiliar contábil | 4131-10 · Auxiliar de contabilidade | — | Ensino médio | 2 | 1 | 0 | 2027-02-01 |
| PC-04 · Analista de crédito | 2525-25 · Analista de crédito (instituições financeiras) | — | Superior completo | 4 | 2 | 0 | 2027-04-01 |
| PC-05 · Caixa | 4211-99 | — | Ensino médio | 1 | 1 | 0 | 2027-05-01 |
| PC-06 · Coordenador de cobrança | — | — | Superior completo | 2 | 1 | 0 | 2027-05-01 |

El perfil lo aprueba una persona: aquí se dice qué le falta frente a su ocupación y qué requisito no se apoya en una tarea.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PC-01_contador.docx`
- `10-perfiles/PC-02_contador-tributario.docx`
- `10-perfiles/PC-05_caixa.docx`
- `10-perfiles/PC-06_coordenador-de-cobranca.docx`
- Fuentes técnicas: F-06 (families/criterio-chro/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. No se creó la tarea programada porque en esta prueba nadie dio un sí. Para correrlo a mano: `/criterio-roles:roles-wake`.

La corrida quedó registrada como `2026-11-16-roles-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.