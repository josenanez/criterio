# /criterio-roles:profile-map 

Corrí el mapa de perfiles del periodo 2026-11 para Banco Bandeirante Sintético. Lo hice con `--today 2026-11-16`, con los términos 1.6 vigentes y con una sola entidad configurada. Las cifras y los plazos salen del motor, sin nada mío.

# El mapa de los perfiles · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.2 · **Comando:** `profile-map`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PC-01 · Contador y PC-02 · Contador tributário: la misma ocupación 2522-10 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PC-01_contador.docx` · `10-perfiles/PC-02_contador-tributario.docx` |

## El resultado

| Perfil | Ocupación |
|---|---|
| PC-01 · Contador | 2522-10 · Contador |
| PC-02 · Contador tributário | 2522-10 · Contador |
| PC-03 · Auxiliar contábil | 4131-10 · Auxiliar de contabilidade |
| PC-04 · Analista de crédito | 2525-25 · Analista de crédito (instituições financeiras) |
| PC-05 · Caixa | 4211-99 |
| PC-06 · Coordenador de cobrança | — |

| Se solapan | Ocupación | En común |
|---|---|---|
| PC-01 y PC-02 | 2522-10 | 75 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-perfiles/PC-01_contador.docx`
- `10-perfiles/PC-02_contador-tributario.docx`
- Fuentes técnicas: F-06 (families/criterio-chro/FUENTES.es.md)

**Registro:**
- La salida quedó en `estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/salida-profile-map.md`.
- La corrida quedó registrada como `2026-11-16-profile-map-1`.
- El motor no pidió la aceptación de términos, porque ya estaba registrada. Por eso no registré a José Francisco Ñáñez.
- El reporte no trae ocupaciones afines sin perfil. Dice solo que PC-06 no tiene ocupación en el estándar.