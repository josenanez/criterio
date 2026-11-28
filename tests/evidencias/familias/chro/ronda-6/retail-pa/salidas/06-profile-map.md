# /criterio-roles:profile-map 

Los perfiles PT-01 y PT-02 comparten ocupación y requisitos. PT-04 no tiene ocupación asignada en el estándar.

# El mapa de los perfiles · Almacenes del Istmo Sintéticos · periodo 2026-11

**Entidad:** Almacenes del Istmo Sintéticos (15565432122012) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.1.0 · **Comando:** `profile-map`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PT-01 · Cajero de tienda y PT-02 · Cajero de autoservicio: la misma ocupación 41-2011.00 y 67 % de los requisitos en común | — | — | — | `10-perfiles/PT-01_cajero-de-tienda.docx` · `10-perfiles/PT-02_cajero-de-autoservicio.docx` |

## El resultado

| Perfil | Ocupación |
|---|---|
| PT-01 · Cajero de tienda | 41-2011.00 · Cashiers (synthetic) |
| PT-02 · Cajero de autoservicio | 41-2011.00 · Cashiers (synthetic) |
| PT-03 · Supervisor de tienda | 41-1011.00 · First-Line Supervisors of Retail Sales Workers (synthetic) |
| PT-04 · Almacenista | — |

| Se solapan | Ocupación | En común |
|---|---|---|
| PT-01 y PT-02 | 41-2011.00 | 67 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Estándar de ocupaciones y umbral de importancia? → O*NET 31.0 (00-referencia/onet-31-0-sintetico), exigible desde 3,5 — tomado de la política de selección
- ¿Equivalencia de los niveles de estudio con la CINE? → Secundaria = 3, Licenciatura = 6 — propuesta desde los perfiles; con O*NET no se compara
- ¿Cada cuántos meses se revisa un perfil y qué no se pide? → 12 meses; edad, sexo, estado civil, fotografía, apariencia — tomado de la política de selección

## Fuentes

- `10-perfiles/PT-01_cajero-de-tienda.docx`
- `10-perfiles/PT-02_cajero-de-autoservicio.docx`
- Fuentes técnicas: F-02, F-16 (families/criterio-chro/FUENTES.es.md)

La corrida quedó registrada como `2026-11-16-profile-map-1`.

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva.

El reporte no trae ninguna sección de ocupaciones afines sin perfil. No la inventé.