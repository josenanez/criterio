# /criterio-roles:roles-wake 

Hoy tocaba `roles-scan` por la revisión semanal. No llegó ningún documento nuevo ni cambiado, así que ningún perfil se llevó a la ficha; el cálculo se rehízo sobre la ficha que ya existía. No había peticiones abiertas. Los términos están vigentes, aceptados por José Francisco Ñáñez el 2026-11-16.

# Qué cambió en los perfiles · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.2 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PC-02 · Contador tributário: el requisito R5 «Homem com menos de 35 anos» pide idade, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PC-02_contador-tributario.docx` |
| 2 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PC-02 · Contador tributário: el requisito R5 «Homem com menos de 35 anos» pide sexo, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PC-02_contador-tributario.docx` |
| 3 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PC-04 · Analista de crédito: el requisito R4 «Gozar de boa saúde» pide saúde, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PC-04_analista-de-credito.docx` |
| 4 | Un requisito pide un dato sensible según la ley del país, o algo que la política de selección prohíbe pedir (`requirement_not_allowed`) | PC-06 · Coordenador de cobrança: el requisito R2 «Estado civil casado» pide estado civil, que no se puede pedir según la política de selección de la organización | — | — | — | `10-perfiles/PC-06_coordenador-de-cobranca.docx` |
| 5 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PC-05 · Caixa: el código 4211-99 no está en CBO | — | — | — | `10-perfiles/PC-05_caixa.docx` |
| 6 | Un perfil no tiene un código de ocupación que lo ate a un estándar, o su código no está en el estándar (`profile_without_occupation`) | PC-06 · Coordenador de cobrança: el perfil no tiene un código de ocupación que lo ate a un estándar | — | — | — | `10-perfiles/PC-06_coordenador-de-cobranca.docx` |
| 7 | Un perfil pasó su fecha de revisión (`profile_review_overdue`) | PC-01 · Contador: tocaba revisarlo el 2026-03-01 | — | — | 260 | `10-perfiles/PC-01_contador.docx` |
| 8 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PC-01 · Contador y PC-02 · Contador tributário: la misma ocupación 2522-10 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PC-01_contador.docx` · `10-perfiles/PC-02_contador-tributario.docx` |
| 9 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | PC-02 · Contador tributário: el requisito R5 «Homem com menos de 35 anos» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfiles/PC-02_contador-tributario.docx` |

## El resultado

**Perfiles en la ficha:** 6 · **Estándar:** CBO, 4 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PC-01_contador.docx`
- `10-perfiles/PC-02_contador-tributario.docx`
- `10-perfiles/PC-04_analista-de-credito.docx`
- `10-perfiles/PC-05_caixa.docx`
- `10-perfiles/PC-06_coordenador-de-cobranca.docx`
- Fuentes técnicas: F-06 (families/criterio-chro/FUENTES.es.md)

---

Quedaron registradas las dos corridas: `2026-11-16-roles-scan-2` y `2026-11-16-roles-wake-1`. Lo que se mostró está guardado en `estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/`.