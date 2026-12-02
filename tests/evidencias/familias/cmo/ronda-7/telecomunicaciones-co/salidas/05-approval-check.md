# /criterio-claims:approval-check 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. El reporte de noviembre trae seis señales: dos piezas publicadas antes de su aprobación, dos bases de contactos sin autorización para mercadeo y dos piezas de influenciadores sin identificar como publicidad. La decisión sobre cada una es de legal y de mercadeo.

# La aprobación y la autorización · Operador Móvil Andino Sintético · periodo 2026-11

**Entidad:** Operador Móvil Andino Sintético (901555218) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.5.0 · **Comando:** `approval-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-05 · Red propia: se publicó el 2026-10-12 y se aprobó el 2026-10-15, después | — | — | 3 | `10-piezas/registro_de_piezas.xlsx` fila 6 |
| 2 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-42 · Cancelación: se publicó el 2026-10-14 y se aprobó el 2026-10-16, después | — | — | 2 | `10-piezas/registro_de_piezas.xlsx` fila 11 |
| 3 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-02: la usa la campaña C-02 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 3 · `40-bases/registro_de_bases_de_contactos.xlsx` fila 3 |
| 4 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-12: la usa la campaña C-12 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plan_de_mercadeo.xlsx` fila 6 · `40-bases/registro_de_bases_de_contactos.xlsx` fila 5 |
| 5 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-04 · Reseña de una creadora: es una pieza pagada a @creadora_sintetica y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_piezas.xlsx` fila 5 |
| 6 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-32 · Visita de un creador: es una pieza pagada a @creador_invitado_sintetico y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_piezas.xlsx` fila 10 |

## El resultado

| Pieza | Canal | Publicada | Aprobada | Aprobó | Pagada a un influenciador | Identificada |
|---|---|---|---|---|---|---|
| P-01 · Instalación en un día | Televisión | 2026-10-03 | 2026-09-28 | Legal | no | — |
| P-02 · Precio bajo | Prensa | 2026-10-06 | 2026-10-02 | Legal | no | — |
| P-03 · Recomendación | Redes sociales | 2026-10-08 | 2026-10-07 | Legal | no | — |
| P-04 · Reseña de una creadora | Instagram | 2026-10-10 | 2026-10-09 | Legal | sí | no |
| P-05 · Red propia | Exteriores | 2026-10-12 | 2026-10-15 | Legal | no | — |
| P-06 · El nuevo teléfono | TikTok | 2026-10-20 | 2026-10-18 | Legal | no | — |
| P-12 · Atención rápida | Radio | 2026-10-05 | 2026-10-01 | Legal | no | — |
| P-22 · Planes prepago | Prensa | 2026-10-07 | 2026-10-03 | Legal | no | — |
| P-32 · Visita de un creador | Instagram | 2026-10-14 | 2026-10-13 | Legal | sí | no |
| P-42 · Cancelación | Redes sociales | 2026-10-14 | 2026-10-16 | Legal | no | — |

| Base de contactos | Campaña | En el registro | Autorización para mercadeo |
|---|---|---|---|
| B-01 | C-01 | sí | sí |
| B-02 | C-02 | sí | no |
| B-12 | C-12 | sí | no |

Quién aprueba cada pieza lo fija la política de publicidad de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-piezas/registro_de_piezas.xlsx`
- `40-bases/registro_de_bases_de_contactos.xlsx`
- `50-campanas/plan_de_mercadeo.xlsx`
- Fuentes técnicas: F-01, F-10 (families/criterio-cmo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-approval-check-1`, y el motor contó 12 hallazgos en ella. Guardé lo mostrado en `corridas/salida-approval-check.md`.